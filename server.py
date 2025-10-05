import os
from mcp.server.fastmcp import FastMCP
from trello import TrelloClient
from dotenv import load_dotenv

load_dotenv()


client = TrelloClient(
    api_key=os.getenv("API_KEY"),
    token=os.getenv("API_TOKEN")
)

mcp = FastMCP("trello-mcp")
