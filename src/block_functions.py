import re
from enum import Enum
from htmlnode import HTMLNode, LeafNode, ParentNode, text_node_to_html_node 
from textnode import TextNode, TextType
from inline_functions import text_to_textnodes

class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED_LIST = "unordered_list"
    ORDERED_LIST = "ordered_list"

def markdown_to_blocks(markdown_document: str):
    
    temp_strs = markdown_document.split("\n\n")
    
    blocks = []
    for temp_str in temp_strs:
        if temp_str == "":
            continue

        blocks.append(temp_str.strip())

    return blocks

def block_to_blocktype(markdown_block: str) -> BlockType:
    lines = markdown_block.split("\n")

    if re.match(r'^(#{1,6})\s+.*', markdown_block):
        return BlockType.HEADING

    if re.match(r'^```[\r]?\n[\s\S]*?\n```$', markdown_block):
        return BlockType.CODE

    if markdown_block.startswith(">"):
        for line in lines:
            if not line.startswith(">"):
                return BlockType.PARAGRAPH
        return BlockType.QUOTE

    if markdown_block.startswith("- "):
        for line in lines:
            if not line.startswith("- "):
                return BlockType.PARAGRAPH

        return BlockType.UNORDERED_LIST

    if markdown_block.startswith("1. "):
        i = 1
        for line in lines:
            if not line.startswith(f"{i}. "):
                return BlockType.PARAGRAPH
            i += 1
        return BlockType.ORDERED_LIST

    return BlockType.PARAGRAPH

def markdown_to_html_node(markdown_doc: str) -> HTMLNode: 
    blocks = markdown_to_blocks(markdown_doc)

    block_to_html_nodes = []

    for block in blocks:
        block_type = block_to_blocktype(block)
        
        match block_type:
            case BlockType.HEADING:
                
                print(block)
            case BlockType.CODE:
                print(block)
            case BlockType.QUOTE:
                print(block)
            case BlockType.UNORDERED_LIST:
                print(block)
            case BlockType.ORDERED_LIST:
                print(block)
            case BlockType.PARAGRAPH:
                print(block)


def text_to_children(text: str) -> list[HTMLNode]:
    
    text_nodes = text_to_textnodes(text)
    html_nodes = [text_node_to_html_node(node) for node in text_nodes]

    return html_nodes


def heading_to_html_node(block: str) -> HTMLNode:
    
    heading_tag_size = len(block) - len(block.lstrip("#"))
    stripped_block = block.lstrip("#")
    cleaned_block = stripped_block.lstrip()

    return ParentNode("h" + str(heading_tag_size), text_to_children(cleaned_block))


if __name__ == "__main__":
    node = heading_to_html_node("## Hello **there**")
    print(node.to_html())
