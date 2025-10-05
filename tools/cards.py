# tools/cards.py
from server import mcp, client


@mcp.tool()
def create_list(board_id: str, list_name: str):
    """
    Create a new list inside a board.
    """
    board = client.get_board(board_id)
    new_list = board.add_list(list_name)
    return f"Created list '{new_list.name}' (id={new_list.id}) in board {board.name}"


@mcp.tool()
def create_card(list_id: str, card_name: str, description: str = ""):
    """
    Create a card inside a given list.
    """
    trello_list = client.get_list(list_id)
    card = trello_list.add_card(card_name, desc=description)
    return f"Created card '{card.name}' (id={card.id}) in list {trello_list.name}"


@mcp.tool()
def delete_card(card_id: str):
    """
    Delete a card from a board by its ID.
    """
    card = client.get_card(card_id)
    card.delete()
    return f"Deleted card {card_id}"


# New function to list all cards in a board
@mcp.tool()
def list_cards_in_board(board_id: str):
    """
    List all cards in a given board by board_id.
    """
    board = client.get_board(board_id)
    cards = []
    for trello_list in board.all_lists():
        for card in trello_list.list_cards():
            cards.append({
                'id': card.id,
                'name': card.name,
                'list': trello_list.name
            })
    return cards


# Tool to create a card in the first list of any board containing 'Trello' in its name
@mcp.tool()
def create_card_in_trello_board(card_name: str, description: str = ""):
    """
    Create a new card in the first list of any board that contains 'Trello' in its name.
    """
    boards = client.list_boards()
    boards = [b for b in boards if 'Trello' in b.name]
    if not boards:
        return "No board with 'Trello' in the name found."
    board = boards[0]
    lists = board.all_lists()
    if not lists:
        return f"No lists found in board '{board.name}'."
    trello_list = lists[0]
    card = trello_list.add_card(card_name, desc=description)
    return f"Created card '{card.name}' (id={card.id}) in list '{trello_list.name}' of board '{board.name}'"
