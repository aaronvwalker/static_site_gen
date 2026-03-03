import unittest
from htmlnode import LeafNode 

class TestLeafNode(unittest.TestCase):

    def test_repr(self):
        node = LeafNode("p", "This is a paragraph", {"class": "text"})
        expected_repr = "LeafNode(tag=p, value=This is a paragraph, props={'class': 'text'})"
        self.assertEqual(repr(node), expected_repr)

    def test_to_html_with_tag_and_props(self):
        node = LeafNode("p", "This is a paragraph", {"class": "text"})  
        expected_html = '<p class="text">This is a paragraph</p>'
        self.assertEqual(node.to_html(), expected_html) 

    def test_to_html_with_tag_no_props(self):
        node = LeafNode("p", "This is a paragraph")  
        expected_html = '<p>This is a paragraph</p>'
        self.assertEqual(node.to_html(), expected_html)