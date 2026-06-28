import os
import dotenv
import httpx
import asyncio

dotenv.load_dotenv(dotenv_path=".env")
api_key = os.getenv("APIKEY")
if api_key is None:
    raise Exception("API key not found")


async def main():
    header = {                                     # 필수
        'Authorization': 'Bearer ' + api_key,
        'Content-Type': 'application/json'
    }
    data = {
        "query": "자바스크립트 문서",        # 필수
        "filters": {"region": "kr"},     # 선택
    }
    async with httpx.AsyncClient() as client:
        response = await client.post("https://kagi.com/api/v1/search", headers=header, json=data)
    # TODO: 응답 결과를 정제하는 코드 필요
    print(response.json())


if __name__ == "__main__":
    asyncio.run(main())
