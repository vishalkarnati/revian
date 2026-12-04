import asyncio

from backend.ai.services.llm_service import generate_response



async def main():

    prompt = """
    Give numbers from 1 to 5.
    """

    response = await generate_response(prompt)

    print("\nRevian AI Response:\n")

    print(response)


if __name__ == "__main__":
    asyncio.run(main())