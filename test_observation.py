import asyncio, unittest
import app
class Page:
 async def evaluate(self, script): return 'Página de teste: conteúdo visível'
 async def screenshot(self, **kw): return 'dGVzdA=='
class Browser:
 async def get_current_page(self): return Page()
class ObservationTests(unittest.IsolatedAsyncioTestCase):
 async def test_observes_existing_page_without_starting_task(self):
  r=app.Runtime(); r.browser=Browser(); before=r.current
  self.assertTrue(hasattr(r,'observe'), 'Voz sem ferramenta de observação')
  result=await r.observe()
  self.assertTrue(result['ok']); self.assertIn('conteúdo visível',result['text']); self.assertEqual(result['image'],'dGVzdA=='); self.assertEqual(r.current,before)
 async def test_reports_browser_not_started(self):
  r=app.Runtime()
  self.assertTrue(hasattr(r,'observe'), 'Voz sem ferramenta de observação')
  self.assertFalse((await r.observe())['ok'])
if __name__=='__main__': unittest.main()
