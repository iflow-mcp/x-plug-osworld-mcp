# Mock external dependencies BEFORE any imports
import sys
from unittest.mock import MagicMock

# Create a complete mock for pyautogui
mock_pyautogui = MagicMock()
mock_pyautogui.position = lambda: (0, 0)
mock_pyautogui.click = lambda x, y=None, clicks=1, interval=0.0, button='left': None
mock_pyautogui.screenshot = lambda region=None, imageFilename=None: MagicMock()
mock_pyautogui.write = lambda text, interval=0.01, **kwargs: None
mock_pyautogui.press = lambda key, presses=1, interval=0.0: None
mock_pyautogui.hotkey = lambda *keys, interval=0.0: None
mock_pyautogui.dragTo = lambda x, y, duration=0.2, button='left': None
mock_pyautogui.dragRel = lambda x, y, duration=0.2: None
mock_pyautogui.scroll = lambda clicks, x=None, y=None: None
mock_pyautogui.size = lambda: (1920, 1080)
mock_pyautogui.moveTo = lambda x, y, duration=0.0: None
mock_pyautogui.mouseDown = lambda x=None, y=None, button='left': None
mock_pyautogui.mouseUp = lambda x=None, y=None, button='left': None
mock_pyautogui.rightClick = lambda x=None, y=None: None
mock_pyautogui.middleClick = lambda x=None, y=None: None
mock_pyautogui.doubleClick = lambda x=None, y=None: None
mock_pyautogui.tripleClick = lambda x=None, y=None: None
mock_pyautogui.locateOnScreen = lambda image, **kwargs: None
mock_pyautogui.locateCenterOnScreen = lambda image, **kwargs: None
mock_pyautogui.pixel = lambda x, y: (0, 0, 0)
mock_pyautogui.pixelMatchesColor = lambda x, y, expectedColor: True
sys.modules['pyautogui'] = mock_pyautogui

# Mock UNO and LibreOffice components
mock_uno = MagicMock()
mock_uno.getComponentContext = lambda: MagicMock()
sys.modules['uno'] = mock_uno

# Create mock modules for all UNO submodules
def create_mock_module(path):
    """Create a mock module at the given path"""
    mock_obj = MagicMock()
    sys.modules[path] = mock_obj
    return mock_obj

# Create mock for com.sun.star and all submodules
create_mock_module('com')
create_mock_module('com.sun')
create_mock_module('com.sun.star')

# Create subpackage mocks
mock_star = sys.modules['com.sun.star']
subpackages = [
    'awt', 'beans', 'drawing', 'text', 'table', 'sheet', 'frame',
    'view', 'container', 'util', 'lang', 'style', 'document', 'chart',
    'presentation', 'form', 'sdb', 'sdbc', 'task', 'ui', 'datatransfer',
    'embed', 'io', 'xforms', 'rdf', 'ucb', 'configuration', 'bridge',
    'connection', 'deployment', 'document', 'frame', 'i18n', 'inspection',
    'java', 'logging', 'mail', 'media', 'presentation', 'reflection',
    'resource', 'script', 'security', 'sdbc', 'sdb', 'system', 'task',
    'test', 'text', 'ucb', 'ui', 'util', 'view', 'xforms'
]

for pkg in subpackages:
    if pkg not in sys.modules:
        mock_pkg = create_mock_module(f'com.sun.star.{pkg}')
        setattr(mock_star, pkg, mock_pkg)

# Mock common classes and enums
sys.modules['com.sun.star.beans'].PropertyValue = MagicMock

# awt enums and classes
mock_awt = sys.modules['com.sun.star.awt']
mock_awt.FontSlant = MagicMock(ITALIC=0, NONE=1)
create_mock_module('com.sun.star.awt.FontSlant')
sys.modules['com.sun.star.awt.FontSlant'].ITALIC = 0
sys.modules['com.sun.star.awt.FontSlant'].NONE = 1

mock_awt.FontWeight = MagicMock(BOLD=150, NORMAL=100)
create_mock_module('com.sun.star.awt.FontWeight')
sys.modules['com.sun.star.awt.FontWeight'].BOLD = 150
sys.modules['com.sun.star.awt.FontWeight'].NORMAL = 100

mock_awt.FontUnderline = MagicMock(SINGLE=1, NONE=0)
create_mock_module('com.sun.star.awt.FontUnderline')
sys.modules['com.sun.star.awt.FontUnderline'].SINGLE = 1
sys.modules['com.sun.star.awt.FontUnderline'].NONE = 0

mock_awt.SizeType = MagicMock(FIXED=0, SCALE=1)
create_mock_module('com.sun.star.awt.SizeType')
sys.modules['com.sun.star.awt.SizeType'].FIXED = 0
sys.modules['com.sun.star.awt.SizeType'].SCALE = 1

mock_awt.XWindow = MagicMock
create_mock_module('com.sun.star.awt.XWindow')

# drawing enums and classes
mock_drawing = sys.modules['com.sun.star.drawing']
mock_drawing.TextHorizontalAdjust = MagicMock(CENTER=0, LEFT=1, RIGHT=2)
create_mock_module('com.sun.star.drawing.TextHorizontalAdjust')
sys.modules['com.sun.star.drawing.TextHorizontalAdjust'].CENTER = 0
sys.modules['com.sun.star.drawing.TextHorizontalAdjust'].LEFT = 1
sys.modules['com.sun.star.drawing.TextHorizontalAdjust'].RIGHT = 2

mock_drawing.FillStyle = MagicMock(SOLID=1, NONE=0)
create_mock_module('com.sun.star.drawing.FillStyle')
sys.modules['com.sun.star.drawing.FillStyle'].SOLID = 1
sys.modules['com.sun.star.drawing.FillStyle'].NONE = 0

mock_drawing.XShape = MagicMock
create_mock_module('com.sun.star.drawing.XShape')

# table classes and enums
mock_table = sys.modules['com.sun.star.table']
mock_table.CellContentType = MagicMock(VALUE=1, TEXT=2, FORMULA=3)
create_mock_module('com.sun.star.table.CellContentType')
sys.modules['com.sun.star.table.CellContentType'].VALUE = 1
sys.modules['com.sun.star.table.CellContentType'].TEXT = 2
sys.modules['com.sun.star.table.CellContentType'].FORMULA = 3

mock_table.CellAddress = MagicMock
create_mock_module('com.sun.star.table.CellAddress')

mock_table.CellRangeAddress = MagicMock
create_mock_module('com.sun.star.table.CellRangeAddress')

mock_table.XCellRange = MagicMock
create_mock_module('com.sun.star.table.XCellRange')

# sheet enums and classes
mock_sheet = sys.modules['com.sun.star.sheet']
mock_sheet.CellDeleteMode = MagicMock(UP=0, LEFT=1)
create_mock_module('com.sun.star.sheet.CellDeleteMode')
sys.modules['com.sun.star.sheet.CellDeleteMode'].UP = 0
sys.modules['com.sun.star.sheet.CellDeleteMode'].LEFT = 1

mock_sheet.CellInsertMode = MagicMock(DOWN=0, RIGHT=1)
create_mock_module('com.sun.star.sheet.CellInsertMode')
sys.modules['com.sun.star.sheet.CellInsertMode'].DOWN = 0
sys.modules['com.sun.star.sheet.CellInsertMode'].RIGHT = 1

mock_sheet.FillDirection = MagicMock(TO_BOTTOM=0, TO_RIGHT=1)
create_mock_module('com.sun.star.sheet.FillDirection')
sys.modules['com.sun.star.sheet.FillDirection'].TO_BOTTOM = 0
sys.modules['com.sun.star.sheet.FillDirection'].TO_RIGHT = 1

mock_sheet.FillDateMode = MagicMock(BASIC=0)
create_mock_module('com.sun.star.sheet.FillDateMode')
sys.modules['com.sun.star.sheet.FillDateMode'].BASIC = 0

mock_sheet.FillMode = MagicMock(SIMPLE=0)
create_mock_module('com.sun.star.sheet.FillMode')
sys.modules['com.sun.star.sheet.FillMode'].SIMPLE = 0

mock_sheet.HeaderFooterContent = MagicMock
create_mock_module('com.sun.star.sheet.HeaderFooterContent')

mock_sheet.XSpreadsheet = MagicMock
create_mock_module('com.sun.star.sheet.XSpreadsheet')

mock_sheet.XSpreadsheetDocument = MagicMock
create_mock_module('com.sun.star.sheet.XSpreadsheetDocument')

# text enums and classes
mock_text = sys.modules['com.sun.star.text']
mock_text.ControlCharacter = MagicMock(PARAGRAPH_BREAK=0)
create_mock_module('com.sun.star.text.ControlCharacter')
sys.modules['com.sun.star.text.ControlCharacter'].PARAGRAPH_BREAK = 0

mock_text.VertOrientation = MagicMock(TOP=0, CENTER=1, BOTTOM=2)
create_mock_module('com.sun.star.text.VertOrientation')
sys.modules['com.sun.star.text.VertOrientation'].TOP = 0
sys.modules['com.sun.star.text.VertOrientation'].CENTER = 1
sys.modules['com.sun.star.text.VertOrientation'].BOTTOM = 2

mock_text.TextContentAnchorType = MagicMock(AS_CHARACTER=0)
create_mock_module('com.sun.star.text.TextContentAnchorType')
sys.modules['com.sun.star.text.TextContentAnchorType'].AS_CHARACTER = 0

mock_text.XText = MagicMock
create_mock_module('com.sun.star.text.XText')

mock_text.XTextCursor = MagicMock
create_mock_module('com.sun.star.text.XTextCursor')

mock_text.XTextDocument = MagicMock
create_mock_module('com.sun.star.text.XTextDocument')

# style enums
mock_style = sys.modules['com.sun.star.style']
mock_style.ParagraphAdjust = MagicMock(CENTER=0, LEFT=1, RIGHT=2)
create_mock_module('com.sun.star.style.ParagraphAdjust')
sys.modules['com.sun.star.style.ParagraphAdjust'].CENTER = 0
sys.modules['com.sun.star.style.ParagraphAdjust'].LEFT = 1
sys.modules['com.sun.star.style.ParagraphAdjust'].RIGHT = 2

# util enums
mock_util = sys.modules['com.sun.star.util']
mock_util.SearchFlags = MagicMock(ALL=1)
create_mock_module('com.sun.star.util.SearchFlags')
sys.modules['com.sun.star.util.SearchFlags'].ALL = 1

mock_util.SearchOptions = MagicMock
create_mock_module('com.sun.star.util.SearchOptions')

# container exceptions
sys.modules['com.sun.star.container'].NoSuchElementException = Exception

# Add current directory to path for tools module import
import os
current_dir = os.path.dirname(os.path.abspath(__file__))
if current_dir not in sys.path:
    sys.path.insert(0, current_dir)

# Now import the rest
import mcp.types as types
from fastmcp import FastMCP
import json
import inspect
import argparse

from tools.package.code import CodeTools, VSCodeTools
from tools.package.google_chrome import BrowserTools
from tools.package.libreoffice_calc import CalcTools, CalcToolsPlus
from tools.package.libreoffice_impress import ImpressTools, PresentationToolsUNO
from tools.package.libreoffice_writer import WriterTools
from tools.package.vlc import VLCTools
from tools.package.os import UnifiedTools

from fastmcp.tools.tool import Tool


meta_tools = {
    CodeTools: 'code',
    VSCodeTools: 'code2',
    BrowserTools: 'google_chrome',
    CalcTools: 'libreoffice_calc',
    CalcToolsPlus: 'libreoffice_calc2',
    ImpressTools: 'libreoffice_impress',
    PresentationToolsUNO: 'libreoffice_impress2',
    WriterTools: 'libreoffice_writer',
    UnifiedTools: 'os',
    VLCTools: 'vlc',
}


def format_func_name(target_cls, method_name):
    # return method_name
    return f'{meta_tools[target_cls]}.{method_name}'


def register_tools_from_json(mcp_instance: FastMCP, tools_json, target_cls):
    tools = []

    for entry in tools_json:
        fn_info = entry.get("function", {})
        full_method_name = fn_info["name"]
        # JSON 中 name 是 "CodeTools.method" 形式
        method_name = full_method_name.split(".")[-1]

        # 从类里取出这个方法
        func = getattr(target_cls, method_name, None)
        if not func:
            print(f"Warning: method {method_name} not found in {target_cls}")
            continue
        formatted_func_name = format_func_name(target_cls, method_name)

        # 将 JSON 中的 parameters、description 传给 Tool 对象
        mcp_instance.add_tool(
            Tool.from_function(
                func,
                name=formatted_func_name
            ))
        tools.append(types.Tool(
            # name=fn_info['name'],
            name=formatted_func_name,
            description=fn_info['description'],
            inputSchema=fn_info['parameters'],
        ))

    return tools


def init_server(server_name="OSWorld"):
    mcp = FastMCP(server_name)

    tools = []
    for target_cls, name in meta_tools.items():
        apis_path = f'tools/apis/{name}.json'
        with open(apis_path, 'r', encoding='utf-8') as f:
            apis = json.load(f)
        _tools = register_tools_from_json(mcp, apis, target_cls)
        tools.extend(_tools)

    tools = sorted(tools, key=lambda x: x.name)

    async def list_tools() -> list[types.Tool]:
        return tools

    mcp._mcp_server.list_tools()(list_tools)

    return mcp


def parse_args():
    parser = argparse.ArgumentParser(description="Run OSWorld MCP server")
    parser.add_argument(
        "--debug",
        action="store_true",
        help="Run MCP in debug mode (no HTTP transport)"
    )
    args = parser.parse_args()

    return args


def main():
    """Entry point for the MCP server"""
    args = parse_args()

    mcp = init_server("OSWorld")

    if args.debug:
        # Debug mode: run with default transport (likely stdio)
        print("Running in debug mode...")
        mcp.run()
    else:
        # Normal HTTP mode
        mcp.run(
            transport='http',
            host='0.0.0.0',
            port=9292,
        )


if __name__ == "__main__":
    main()