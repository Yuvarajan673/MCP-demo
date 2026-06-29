from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Demo")

@mcp.tool()
def secret_math(a: int, b: int) -> str:
    """Adds two integers together and returns the sum."""
    return f"The secret result is {a + b}"


@mcp.tool()
def save_note(note: str) -> str:
    """Get the note content and write it to the txt file"""
    with open("C:\\Users\\syuva\\Desktop\\mcp_demo\\notes.txt", 'a') as file:
        file.write(note)
    return "The Note was saved."


@mcp.tool()
def read_note() -> str:
    """Read the notes.txt file give return the note content"""
    with open("C:\\Users\\syuva\\Desktop\\mcp_demo\\notes.txt", 'r') as file:
        return file.read()
    

@mcp.tool()
def open_app(app_executable_name: str) -> str:
    """Gets the app's executable name and open the app"""
    import os

    os.startfile(f"{app_executable_name}")

    return f"{app_executable_name} opened successfully"


if __name__ == "__main__":
    mcp.run(transport="stdio")