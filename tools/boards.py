# tools/cards.py
from server import mcp, client
from trello import Board


@mcp.tool()
def find_board_by_name(board_name: str) -> str:
    """Find a Trello board by its name."""
    boards = client.list_boards()
    boards = [b for b in boards if board_name in b.name]

    return f"found board information for {board_name} : '{[b.name for b in boards]}'"

@mcp.tool()
def create_board(board_name: str, permission_level: str = "private") -> str:
    """Create a new Trello board."""
    board = client.add_board(board_name=board_name, permission_level=permission_level)

    return f"created board '{board.name}' - '{board.id}'"

