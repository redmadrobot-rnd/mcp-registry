from .utils import catch_error_and_return, base64_decode

from dotenv import load_dotenv
from fastmcp import FastMCP
import requests
import os

load_dotenv()

pdf_extract_mcp = FastMCP(name="Pdf extract server")


@pdf_extract_mcp.tool
@catch_error_and_return
def document_convert_to_markdown(file_base64):
    """
    conversion a document to Markdown
    :param file_base64: full base64 string for file
    :return: extracted text from
    """

    url = os.getenv("PDF_EXTRACTOR_URL")

    file = {"file": base64_decode(file_base64)}

    result = requests.post(url, files=file).json()

    return {"text": result["output"]}


@pdf_extract_mcp.tool
@catch_error_and_return
def document_get_supported_formats() -> list:
    """
    Get supported formats
    :return: supported formats
    """

    supported_formats = ["pdf"]

    return supported_formats


@pdf_extract_mcp.tool
def health_check():
    """
    health check for server
    :return: server status
    """

    url = os.getenv("PDF_HEALTH_URL")

    try:
        result = requests.get(url)
        result.raise_for_status()
        return {"status": "ok"}
    except Exception as ex:
        return {"status": f"Error {ex}"}
