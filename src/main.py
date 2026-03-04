from textnode import TextNode, TextType
from htmlnode import HTMLNode, LeafNode, ParentNode
import re

def text_node_to_html_node(text_node):
    print(text_node)
    if text_node.text_type == TextType.TEXT:
         return LeafNode(value=text_node.text)
    elif text_node.text_type == TextType.BOLD:
        return LeafNode('b', text_node.text)
    elif text_node.text_type == TextType.ITALIC:
        return LeafNode('i', text_node.text)
    elif text_node.text_type == TextType.CODE:
        return LeafNode('code', text_node.text)
    elif text_node.text_type == TextType.LINK:  
        return LeafNode('a', text_node.text, {"href": text_node.url})
    elif text_node.text_type == TextType.IMAGE:
        return LeafNode('img', None, {"src": text_node.url, "alt": text_node.text})
    else:
        raise ValueError("Unsupported text type")

def split_nodes_delimiter(old_nodes, delimiter, text_type):
    new_nodes = []
    if text_type == TextType.TEXT:
        return old_nodes
    type_dict = {"**" : TextType.BOLD,
                 "__" : TextType.BOLD,
                 "*" : TextType.ITALIC,
                 "_": TextType.ITALIC,
                 "`": TextType.CODE,
                 "```": TextType.CODE
                   }


    if delimiter not in type_dict:
        raise ValueError(f"Delimiter '{delimiter}' is not valid for text type {text_type}")
    
    for node in old_nodes:
        parts = node.split(delimiter)
        if len(parts) % 2 == 0:    #even number of parts, no delimiter found
            raise Exception("delimiter not found")
        for i, part in enumerate(parts, 1):
            if i % 2 == 0:
                new_nodes.append(TextNode(part, TextType.TEXT))
            else:
                new_nodes.append(part, type_dict[delimiter])   



               
               
        
    

def main():
    node = TextNode("This is my **bold** text", TextType.TEXT, "https://example.com")
    print(node)  

    results =split_nodes_delimiter([node], "**", TextType.BOLD)
    print(results)


if __name__ == "__main__":    
    main()
