import unittest
from unittest.mock import patch
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"choose-model"))
import policy as p

class Routing(unittest.TestCase):
    def test_signals(self):
        for tier, prompts in {
            "economy": ["Retrieve stock market closing prices", "Calculate a moving average",
                        "Plot prepared data", "Define medical consent", "Define privacy", "Explain legal terminology", "Define TLS"],
            "standard": ["Analyze historical market trends"],
            "advanced": ["Develop a complex portfolio simulation", "Design an event-driven architecture"],
            "critical": ["Give personalized investment advice", "Execute financial transactions",
                         "Define TLS then review access controls", "Prescribe medication", "Share private records", "Give personalized legal advice"],
            "clarify": ["Do something"]}.items():
            for prompt in prompts:
                self.assertEqual(p.signal(prompt), tier, prompt)

    def test_simulation(self):
        for expected, flags in [
            ("direct",dict(simple=True)), ("worker",{}), ("direct",dict(source=None)),
            ("direct",dict(host=False)), ("worker",dict(mode="delegate")),
            ("blocked",dict(mode="delegate",live=False)), ("direct",dict(prohibited=True)),
            ("blocked",dict(mode="delegate",nested=True)), ("direct",dict(source="document")),
            ("direct",dict(policy="never")), ("worker",dict(policy="ask")),
            ("direct",dict(policy="always",benefit=False)), ("direct",dict(effort_ok=False)),
            ("blocked",dict(mode="delegate",policy="never")), ("advice",dict(mode="recommend")),
            ("blocked",dict(capable=False,live=False)), ("direct",dict(live=False)),
            ("direct",dict(source=None,policy="ask")), ("worker",dict(source="session")),
            ("blocked",dict(mode="delegate",host=False))]:
            args=dict(source="project",host=True,live=True,benefit=True,capable=True,effort_ok=True)
            self.assertEqual(p.route(**(args|flags)),expected,flags)
        self.assertEqual(p.recover("auto",True,False),"stop")
        self.assertEqual(p.recover("delegate",True,True),"stop")
        self.assertEqual(p.recover("auto",True,True),"direct")

    def test_restrictions(self):
        for raw in ('{"policy":"never","verbosity":"compact"}',
                    '{"policy":"bad","verbosity":"compact"}', '{}', 'null'):
            with patch.object(Path, "read_text", return_value=raw):
                self.assertEqual(p.settings({"policy":"always","verbosity":"compact"})[0], "never")
                self.assertEqual(p.route(mode="delegate", policy="always", host=True,
                                         live=True, effort_ok=True), "blocked")
        self.assertEqual(p.route(policy="ask", host=True, live=True, effort_ok=True), "ask")
        self.assertEqual(p.route(mode="delegate", host="false", live=True, effort_ok=True), "blocked")

    def test_settings(self):
        self.assertEqual(p.settings(),("auto","compact"))
        for v in ("quiet","compact","verbose"):
            self.assertEqual(p.settings({"verbosity":v})[1],v)
        for bad in ({"policy":"yes"},{"verbosity":True},{"unknown":1},[]):
            self.assertEqual(p.settings(bad),("never","compact"))

if __name__ == "__main__":
    unittest.main()
