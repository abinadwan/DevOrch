"""Verify the approved skill display names and portable listing metadata."""
import json
from pathlib import Path
import unittest

import yaml


ROOT = Path(__file__).resolve().parents[1]
APPROVED_NAMES = {
    "brainstorming": "Design Exploration",
    "codebase-design": "Module Design",
    "development-orchestration": "Development Orchestration",
    "dispatching-parallel-agents": "Parallel Task Coordination",
    "domain-modeling": "Domain Modeling",
    "executing-plans": "Implementation Execution",
    "finishing-a-development-branch": "Integration & Release Management",
    "handoff": "Context Handoff & Continuity",
    "improve-codebase-architecture": "Architecture Review",
    "prototype": "Interactive Prototyping",
    "receiving-code-review": "Code Review Resolution",
    "requesting-code-review": "Code Review",
    "retro": "Engineering Retrospective",
    "skill-discovery": "Skill Discovery & Routing",
    "subagent-driven-development": "Delegated Development",
    "systematic-debugging": "Systematic Debugging",
    "technology-intelligence": "Technology Intelligence",
    "technology-selection": "Technology Selection",
    "test-driven-development": "Test-Driven Development",
    "to-tickets": "Ticket Engineering",
    "triage": "Issue & PR Triage",
    "using-git-worktrees": "Git Workspace Isolation",
    "verification-before-completion": "Verification Before Completion",
    "wayfinder": "Decision Mapping",
    "writing-plans": "Implementation Planning",
    "writing-skills": "Skill Engineering",
}


class PresentationTests(unittest.TestCase):
    def test_approved_skill_display_names_by_technical_id(self):
        descriptors = sorted((ROOT / "skills").glob("*/agents/openai.yaml"))
        self.assertEqual({path.parents[1].name for path in descriptors}, APPROVED_NAMES.keys())
        for path in descriptors:
            skill_id = path.parents[1].name
            with self.subTest(skill_id=skill_id):
                interface = yaml.safe_load(path.read_bytes())["interface"]
                self.assertEqual(interface["display_name"], APPROVED_NAMES[skill_id])

    def test_website_uses_the_portable_openai_listing_field(self):
        manifest = json.loads((ROOT / "plugin.json").read_bytes())
        interface = manifest["extensions"]["com.openai"]["interface"]
        self.assertEqual(interface.get("websiteURL"), "https://github.com/abinadwan/DevOrch")


if __name__ == "__main__":
    unittest.main()
