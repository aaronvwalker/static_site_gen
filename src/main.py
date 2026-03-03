from textnode import TextNode, TextType
from htmlnode import HTMLNode, LeafNode, ParentNode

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


def main():
    node = TextNode("This is my text", TextType.TEXT, "https://example.com")
    print(node)  


if __name__ == "__main__":    
    main()
