"""Check promotion workflow and environment isolation across the shipped clients."""
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


class PromotionGuidance(unittest.TestCase):
    def test_client_parity_and_live_capability_checks(self):
        clients = [
            ("plugins", ".codex-plugin/plugin.json", ".mcp.json"),
            ("claude", ".claude-plugin/plugin.json", ".mcp.json"),
            ("antigravity", "plugin.json", "mcp_config.json"),
        ]
        for name, url in [
            ("castloop-studio", "https://studio.castloop.ai/mcp"),
            ("castloop-studio-sit", "https://castloop-sit.xverse.cn/mcp"),
        ]:
            versions = set()
            for root, manifest, config in clients:
                with self.subTest(plugin=name, client=root):
                    package = ROOT / root / name
                    versions.add(json.loads((package / manifest).read_text(encoding="utf-8"))["version"])
                    servers = json.loads((package / config).read_text(encoding="utf-8"))["mcpServers"]
                    key = "mcp" if root == "antigravity" else name
                    self.assertEqual(set(servers), {key})
                    self.assertEqual(servers[key]["url"], url)
                    guide = (package / "skills/studio-creation/SKILL.md").read_text(encoding="utf-8")
                    for term in ("smartStoryboard", "creatorIdea", "priorDraft", "sourceLanguage",
                                 "expectedRevision", "capabilities.remix", "quote_remix_analysis",
                                 "plan_remix", "allowCharge", "detachAudio", "watermark"):
                        self.assertIn(term, guide, term)
            self.assertEqual(len(versions), 1)
