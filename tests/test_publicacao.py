import importlib.util
import tempfile
import unittest
from pathlib import Path
spec=importlib.util.spec_from_file_location("build",Path("scripts/preparar-publicacao.py"))
m=importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
class TestBuild(unittest.TestCase):
    def test_reference(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d); page=root/"teste"/"index.html";page.parent.mkdir()
            self.assertEqual(m.local_target(root,page,"art.jpg"),page.parent/"art.jpg")
            self.assertIsNone(m.local_target(root,page,"https://example.com/photo.jpg"))
            self.assertIsNone(m.local_target(root,page,"data:image/png;base64,a"))
            self.assertEqual(m.local_target(root,page,"/assets/photo%20a.jpg"),root/"assets"/"photo a.jpg")
            with self.assertRaises(ValueError):m.local_target(root,page,"../../outside.jpg")
    def test_parser(self):
        p=m.Page();p.feed('<img src="capa.jpg"><video poster="poster.jpg"><source src="video.mp4"></video><meta property="og:image" content="preview.jpg">')
        self.assertEqual(p.references,["capa.jpg","poster.jpg","video.mp4"])
        self.assertEqual(p.meta["og:image"],"preview.jpg")
    def test_legacy_not_optimized(self):
        m.optimize(Path("casamentowesleyemaysa"))
    def test_new_preview(self):
        from PIL import Image
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)/"novo-convite";p.mkdir()
            Image.new("RGB",(1400,900),"red").save(p/"preview.png")
            original=(p/"preview.png").read_bytes()
            (p/"index.html").write_text('<html><head><meta property="og:image" content="preview.png"></head><body>Teste</body></html>')
            m.optimize(p)
            self.assertEqual(original,(p/"preview.png").read_bytes())
            self.assertTrue((p/"preview-otimizada.jpg").exists())
            self.assertIn("https://digital.kgconvites.com.br/novo-convite/preview-otimizada.jpg",(p/"index.html").read_text())
            with Image.open(p/"preview-otimizada.jpg") as im:self.assertLessEqual(max(im.size),1200)
if __name__=="__main__":unittest.main()
