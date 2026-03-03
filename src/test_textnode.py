import unittest

from textnode import TextNode, TextType

class TestTextNode(unittest.TestCase):

    def test_repr(self):
        node = TextNode("This is a text node", TextType.BOLD, url="https://example.com")
        expected_repr = "TextNode(text=This is a text node, text_type=TextType.BOLD, url=https://example.com)"
        self.assertEqual(repr(node), expected_repr)

    def test_eq(self):
        node1 = TextNode("This is a text node", TextType.BOLD, url="https://example.com")
        node2 = TextNode("This is a text node", TextType.BOLD, url="https://example.com")
        self.assertEqual(node1, node2)
    
    def test_not_eq(self):
        node1 = TextNode("This is a text node", TextType.BOLD, url="https://example.com")
        node2 = TextNode("This is a different text node", TextType.BOLD, url="https://example.com")
        self.assertNotEqual(node1, node2)   
        

if __name__ == "__main__":
    unittest.main()