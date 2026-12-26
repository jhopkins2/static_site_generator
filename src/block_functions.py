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
                block_to_html_nodes.append(heading_to_html_node(block))                
            case BlockType.CODE:
                block_to_html_nodes.append(code_to_html_node(block))
            case BlockType.QUOTE:
                block_to_html_nodes.append(quote_to_html_node(block))
            case BlockType.UNORDERED_LIST:
                block_to_html_nodes.append(unordered_list_to_html_node(block))
            case BlockType.ORDERED_LIST:
                block_to_html_nodes.append(ordered_list_to_html_node(block))
            case BlockType.PARAGRAPH:
                block_to_html_nodes.append(paragraph_to_html_node(block))

    return ParentNode("div", block_to_html_nodes)


def text_to_children(text: str) -> list[HTMLNode]:
    
    text_nodes = text_to_textnodes(text)
    html_nodes = [text_node_to_html_node(node) for node in text_nodes]

    return html_nodes


def heading_to_html_node(block: str) -> ParentNode:
    
    heading_tag_size = len(block) - len(block.lstrip("#"))
    stripped_block = block.lstrip("#")
    cleaned_block = stripped_block.lstrip()

    return ParentNode("h" + str(heading_tag_size), text_to_children(cleaned_block))

def paragraph_to_html_node(block: str) -> ParentNode:
    line = block.replace('\n', ' ')
    cleaned_line = line.lstrip()

    return ParentNode("p", text_to_children(cleaned_line))

def quote_to_html_node(block: str) -> ParentNode:
    lines = block.split("\n")
    cleaned_lines = [line.lstrip(">").strip() for line in lines]
    combined_line = " ".join(cleaned_lines)
    return ParentNode("blockquote", text_to_children(combined_line))

def unordered_list_to_html_node(block: str) -> ParentNode:
    cleaned_block = block.strip()
    lines = cleaned_block.split("\n")
    
    list_items = []
    for line in lines:
        cleaned_line = line.strip()
        list_items.append(ParentNode("li", text_to_children(cleaned_line[2:])))

    return ParentNode("ul", list_items)

def ordered_list_to_html_node(block: str) -> ParentNode:
    cleaned_block = block.strip()
    lines = cleaned_block.split("\n")
    
    list_items = []
    for line in lines:
        cleaned_line = line.strip()
        split_line = cleaned_line.split(". ", 1)
        list_items.append(ParentNode("li", text_to_children(split_line[1])))

    return ParentNode("ol", list_items)

def code_to_html_node(block: str) -> ParentNode:
    cleaned_block = block.strip().strip('`').lstrip('\n')
    code_node = TextNode(cleaned_block, TextType.CODE)
    code_html_node = text_node_to_html_node(code_node)

    return ParentNode("pre", [code_html_node])


if __name__ == "__main__":
    None

