from uuid import UUID

from sqlalchemy.orm import Session

from app.features.conversations.models.conversation_context import ConversationContext


class ConversationContextService:

    @staticmethod
    def get_context( db: Session, conversation_id: UUID ):

        return (
            db.query(ConversationContext)
            .filter(
                ConversationContext.conversation_id == conversation_id
            )
            .first()
        )

    @staticmethod
    def update_context(
        db: Session,
        conversation_id: UUID,
        customer_id: int = None,
        customer_name: str = None,
        document_ids: list[int] = None
    ):

        context = ConversationContextService.get_context( db=db, conversation_id=conversation_id )
        
        if not context:
            context = ConversationContext( conversation_id=conversation_id )
            db.add(context)

        context.active_customer_id = customer_id
        context.active_customer_name = customer_name
        context.active_document_ids = document_ids or []

        try:
            db.commit()
            db.refresh(context)

            return context

        except Exception:
            db.rollback()
            raise

    @staticmethod
    def clear_context( db: Session, conversation_id: UUID ):

        context = ConversationContextService.get_context( db=db,  conversation_id=conversation_id )
        if not context:
            return None

        context.active_customer_id = None
        context.active_customer_name = None
        context.active_document_ids = []

        try:
            db.commit()
            db.refresh(context)

            return context

        except Exception:
            db.rollback()
            raise


    @staticmethod
    def activate_customer(
        db: Session,
        conversation_id: UUID,
        customer_id: int,
        customer_name: str,
        document_ids: list[int] = None
    ):

        return ConversationContextService.update_context(
            db=db,
            conversation_id=conversation_id,
            customer_id=customer_id,
            customer_name=customer_name,
            document_ids=document_ids or []
        )


    @staticmethod
    def get_active_customer( db: Session, conversation_id: UUID ):

        context = ConversationContextService.get_context(
            db=db,
            conversation_id=conversation_id
        )

        if not context:
            return None

        if not context.active_customer_id:
            return None

        return {
            "customer_id": context.active_customer_id,
            "customer_name": context.active_customer_name,
            "document_ids": context.active_document_ids or []
        }


    @staticmethod
    def update_context_from_document_results(
        db: Session,
        conversation_id: UUID,
        rows: list[dict]
    ):

        if not rows:
            return None

        # Extract unique customer IDs
        customer_ids = {
            row.get("customer_id")
            for row in rows
            if row.get("customer_id") is not None
        }

        # Only update context when results belong to one customer
        if len(customer_ids) != 1:
            return None

        customer_id = customer_ids.pop()

        # Extract customer name
        customer_names = {
            row.get("customer_name")
            for row in rows
            if row.get("customer_name")
        }

        customer_name = (
            next(iter(customer_names))
            if customer_names
            else None
        )

        # Extract document IDs
        document_ids = list({
            row.get("document_id")
            for row in rows
            if row.get("document_id") is not None
        })

        return ConversationContextService.activate_customer(
            db=db,
            conversation_id=conversation_id,
            customer_id=customer_id,
            customer_name=customer_name,
            document_ids=document_ids
        )