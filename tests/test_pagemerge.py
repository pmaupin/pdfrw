import unittest

from pdfrw import PdfArray, PdfDict, PdfName
from pdfrw.pagemerge import RectXObj


class TestRectXObj(unittest.TestCase):
    def test_resize_by_height_and_width(self):
        page = PdfDict(Type=PdfName.Page, MediaBox=PdfArray([0, 0, 200, 100]),
                       Resources=PdfDict(), Contents=PdfDict(stream="q Q"))
        obj = RectXObj(page)
        obj.x, obj.y = 10, 20

        obj.h = 50
        self.assertEqual(list(obj.box), [10, 20, 110, 70])
        self.assertEqual(list(obj.Matrix), [0.5, 0, 0, 0.5, 10, 20])

        obj.w = 300
        self.assertEqual(list(obj.box), [10, 20, 310, 170])
        self.assertEqual(list(obj.Matrix), [1.5, 0, 0, 1.5, 10, 20])
