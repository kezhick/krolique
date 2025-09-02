from direct.showbase.ShowBase import ShowBase
from panda3d.core import TextNode

class TestApp(ShowBase):
    def __init__(self):
        ShowBase.__init__(self)

        # Load the font
        # Panda3D expects Unix-style paths, even on Windows.
        cyrillic_font = self.loader.loadFont('/c/Windows/Fonts/arial.ttf')

        # Create a text node
        text_node = TextNode('test_text')
        text_node.setText("Привет, мир!")
        text_node.setEncoding(TextNode.E_utf8)
        text_node.setFont(cyrillic_font)

        # Attach the text to the scene
        text_np = self.aspect2d.attachNewNode(text_node)
        text_np.setScale(0.1)

app = TestApp()
app.run()