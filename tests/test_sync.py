"""Tests for scripts/sync.py, on a fake upstream tree like Claude Code Game Studios."""
from __future__ import annotations

import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("sync", ROOT / "scripts" / "sync.py")
sync = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sync)

ORG = {"producer": None, "technical-director": "producer", "lead-programmer": "technical-director"}


def fake_stack(org: dict[str, str | None] = ORG) -> dict:
    stack = json.loads((ROOT / "stack.json").read_text())
    stack["org"] = dict(org)
    stack["models"]["directors"] = ["producer", "technical-director"]
    stack["presets"]["light"]["agents"] = ["producer", "lead-programmer"]
    return stack


def fake_upstream(tmp: Path, slugs: list[str]) -> Path:
    agents = tmp / "up" / ".claude" / "agents"
    agents.mkdir(parents=True)
    for slug in slugs:
        (agents / f"{slug}.md").write_text(
            f'---\nname: {slug}\ndescription: "Role of {slug}: does things."\nmodel: opus\n---\n\nBody of {slug}.\n'
        )
    (agents / "README.txt").write_text("not an agent")
    return tmp / "up"


class ReadAgentsTest(unittest.TestCase):
    def test_reads_every_markdown_agent_with_its_description(self) -> None:
        with tempfile.TemporaryDirectory() as t:
            up = fake_upstream(Path(t), ["producer", "lead-programmer"])
            agents = sync.read_agents(up, ".claude/agents")
        self.assertEqual(sorted(agents), ["lead-programmer", "producer"])
        self.assertEqual(agents["producer"]["description"], "Role of producer: does things.")

    def test_missing_agents_dir_is_an_error_naming_the_path(self) -> None:
        with tempfile.TemporaryDirectory() as t:
            with self.assertRaisesRegex(SystemExit, "agents"):
                sync.read_agents(Path(t), ".claude/agents")


class OrgTest(unittest.TestCase):
    def test_upstream_agent_missing_from_org_is_reported(self) -> None:
        agents = {s: {} for s in [*ORG, "new-role"]}
        self.assertEqual(sync.unmapped(agents, ORG), ["new-role"])

    def test_org_entry_no_longer_upstream_is_reported(self) -> None:
        agents = {s: {} for s in ["producer", "technical-director"]}
        self.assertEqual(sync.stale(agents, ORG), ["lead-programmer"])

    def test_valid_org_has_no_errors(self) -> None:
        self.assertEqual(sync.validate_org(ORG), [])

    def test_two_roots_are_an_error(self) -> None:
        errors = sync.validate_org({"producer": None, "writer": None})
        self.assertTrue(any("root" in e for e in errors), errors)

    def test_parent_outside_org_is_an_error(self) -> None:
        errors = sync.validate_org({"producer": None, "writer": "ghost"})
        self.assertTrue(any("ghost" in e for e in errors), errors)

    def test_cycle_is_an_error(self) -> None:
        errors = sync.validate_org({"producer": None, "a": "b", "b": "a"})
        self.assertTrue(any("cycle" in e for e in errors), errors)


class RenderTest(unittest.TestCase):
    def test_agent_points_at_its_ccgs_role_file_and_boss(self) -> None:
        text = sync.render_agent("lead-programmer", {"description": "Leads code."}, "technical-director")
        self.assertIn("reportsTo: technical-director", text)
        self.assertIn("`.claude/agents/lead-programmer.md`", text)
        self.assertIn("blocked", text)  # no live human: ask on the task, then block

    def test_root_agent_reports_to_null(self) -> None:
        text = sync.render_agent("producer", {"description": "Ships."}, None)
        self.assertIn("reportsTo: null", text)

    def test_description_with_quotes_stays_valid_frontmatter(self) -> None:
        text = sync.render_agent("writer", {"description": 'Says "hi": often'}, "producer")
        line = next(l for l in text.splitlines() if l.startswith("description:"))
        self.assertEqual(json.loads(line.split(":", 1)[1]), 'Says "hi": often')

    def test_directors_get_the_director_model_and_others_the_default(self) -> None:
        stack = fake_stack()
        yaml = sync.render_paperclip_yaml(stack, list(ORG), cwd=None)
        blocks = sync.yaml_agent_blocks(yaml)
        self.assertIn(stack["models"]["director_model"], blocks["producer"])
        self.assertIn(stack["models"]["default_model"], blocks["lead-programmer"])
        self.assertNotIn(stack["models"]["director_model"], blocks["lead-programmer"])

    def test_every_agent_forces_the_subagent_model(self) -> None:
        yaml = sync.render_paperclip_yaml(fake_stack(), list(ORG), cwd=None)
        for slug, block in sync.yaml_agent_blocks(yaml).items():
            self.assertIn('CLAUDE_CODE_SUBAGENT_MODEL_FORCE: "1"', block, slug)

    def test_every_agent_runs_on_the_installed_claude_code(self) -> None:
        # Paperclip 2026.1202's default ACP engine bundles Claude Code 2.1.257,
        # too old for claude-sonnet-5-5; engine cli uses the user's own install.
        yaml = sync.render_paperclip_yaml(fake_stack(), list(ORG), cwd=None)
        for slug, block in sync.yaml_agent_blocks(yaml).items():
            self.assertIn("engine: cli", block, slug)

    def test_cwd_only_in_local_packages(self) -> None:
        stack = fake_stack()
        self.assertNotIn("cwd:", sync.render_paperclip_yaml(stack, list(ORG), cwd=None))
        local = sync.render_paperclip_yaml(stack, list(ORG), cwd="/games/demo")
        self.assertEqual(local.count('cwd: "/games/demo"'), len(ORG))


class PresetTest(unittest.TestCase):
    def test_member_whose_boss_is_left_out_reports_to_the_nearest_member_above(self) -> None:
        org = sync.preset_org(ORG, ["producer", "lead-programmer"])
        self.assertEqual(org, {"producer": None, "lead-programmer": "producer"})

    def test_all_keeps_the_whole_org(self) -> None:
        self.assertEqual(sync.preset_org(ORG, "all"), ORG)

    def test_preset_without_the_root_is_an_error(self) -> None:
        with self.assertRaisesRegex(SystemExit, "producer"):
            sync.preset_org(ORG, ["lead-programmer"])

    def test_preset_naming_an_unknown_agent_is_an_error(self) -> None:
        with self.assertRaisesRegex(SystemExit, "ghost"):
            sync.preset_org(ORG, ["producer", "ghost"])

    def test_light_package_holds_only_its_agents_and_studio_holds_all(self) -> None:
        stack, agents = fake_stack(), {s: {} for s in ORG}
        light = sync.render_package(stack, agents, cwd=None, preset="light")
        studio = sync.render_package(stack, agents, cwd=None, preset="studio")
        self.assertEqual(sorted(k for k in light if k.startswith("agents/")),
                         ["agents/lead-programmer/AGENTS.md", "agents/producer/AGENTS.md"])
        self.assertEqual(len([k for k in studio if k.startswith("agents/")]), len(ORG))
        self.assertIn("reportsTo: producer", light["agents/lead-programmer/AGENTS.md"])

    def test_each_preset_names_its_company(self) -> None:
        stack, agents = fake_stack(), {s: {} for s in ORG}
        for preset in sync.presets_of(stack):
            cfg = stack["presets"][preset]
            files = sync.render_package(stack, agents, cwd=None, preset=preset)
            self.assertIn(f"name: {cfg['company_name']}", files["COMPANY.md"])

    def test_kickoff_task_goes_to_the_root_in_the_game_project(self) -> None:
        files = sync.render_package(fake_stack(), {s: {} for s in ORG}, cwd=None, preset="light")
        task = files["projects/game/tasks/kickoff/TASK.md"]
        self.assertIn("assignee: producer", task)
        self.assertIn("project: game", task)
        self.assertIn("ask the board", task)  # no game idea yet: the board answers in the UI


class ModesTest(unittest.TestCase):
    TEMPLATE = "schema_version: 1\n\nframework:\n  version: 1.3.0\n# `/start` adds modes here\n"

    def test_modes_block_sets_rigor_and_autonomous_automation(self) -> None:
        block = sync.render_modes({"rigor": "minimal", "automation": "autonomous"})
        self.assertIn("modes:\n  rigor: minimal\n  automation: autonomous\n", block)

    def test_apply_appends_modes_to_a_fresh_project_yaml(self) -> None:
        with tempfile.TemporaryDirectory() as t:
            path = Path(t) / "project.yaml"
            path.write_text(self.TEMPLATE)
            note = sync.apply_modes(path, {"rigor": "full", "automation": "autonomous"})
            text = path.read_text()
        self.assertTrue(text.startswith(self.TEMPLATE))
        self.assertIn("  rigor: full\n", text)
        self.assertIn("project.yaml", note)

    def test_apply_leaves_existing_modes_alone_and_says_so(self) -> None:
        with tempfile.TemporaryDirectory() as t:
            path = Path(t) / "project.yaml"
            path.write_text(self.TEMPLATE + "modes:\n  rigor: standard\n")
            note = sync.apply_modes(path, {"rigor": "full", "automation": "autonomous"})
            text = path.read_text()
        self.assertEqual(text, self.TEMPLATE + "modes:\n  rigor: standard\n")
        self.assertIn("autonomous", note)

    def test_missing_project_yaml_is_an_error_naming_the_path(self) -> None:
        with tempfile.TemporaryDirectory() as t:
            with self.assertRaisesRegex(SystemExit, "project.yaml"):
                sync.apply_modes(Path(t) / "project.yaml", {"rigor": "full", "automation": "autonomous"})


class PackageTest(unittest.TestCase):
    def build(self, tmp: Path) -> Path:
        up = fake_upstream(tmp, list(ORG))
        out = tmp / "company"
        sync.build_all(fake_stack(), sync.read_agents(up, ".claude/agents"), out)
        return out / "studio"

    def test_one_package_folder_per_preset(self) -> None:
        with tempfile.TemporaryDirectory() as t:
            out = self.build(Path(t)).parent
            self.assertEqual(sorted(p.name for p in out.iterdir()), sorted(sync.presets_of(fake_stack())))

    def test_check_flags_a_stray_file_outside_the_preset_folders(self) -> None:
        with tempfile.TemporaryDirectory() as t:
            out = self.build(Path(t)).parent
            (out / "COMPANY.md").write_text("old layout\n")
            errors = sync.check_all(fake_stack(), out)
            self.assertTrue(any("COMPANY.md" in e for e in errors), errors)

    def test_package_has_company_project_and_one_folder_per_agent(self) -> None:
        with tempfile.TemporaryDirectory() as t:
            out = self.build(Path(t))
            self.assertTrue((out / "COMPANY.md").is_file())
            self.assertTrue((out / "projects" / "game" / "PROJECT.md").is_file())
            self.assertEqual(sorted(p.name for p in (out / "agents").iterdir()), sorted(ORG))

    def test_check_passes_on_a_fresh_package(self) -> None:
        with tempfile.TemporaryDirectory() as t:
            out = self.build(Path(t))
            self.assertEqual(sync.check_package(fake_stack(), out, "studio"), [])

    def test_check_finds_an_agent_folder_missing(self) -> None:
        with tempfile.TemporaryDirectory() as t:
            out = self.build(Path(t))
            (out / "agents" / "lead-programmer" / "AGENTS.md").unlink()
            errors = sync.check_package(fake_stack(), out, "studio")
            self.assertTrue(any("lead-programmer" in e for e in errors), errors)

    def test_check_finds_a_hand_edit(self) -> None:
        with tempfile.TemporaryDirectory() as t:
            out = self.build(Path(t))
            (out / "COMPANY.md").write_text("edited by hand\n")
            errors = sync.check_package(fake_stack(), out, "studio")
            self.assertTrue(any("COMPANY.md" in e for e in errors), errors)

    def test_rebuild_removes_agents_that_left_the_org(self) -> None:
        with tempfile.TemporaryDirectory() as t:
            out = self.build(Path(t))
            (out / "agents" / "old-role").mkdir()
            up = Path(t) / "up"
            sync.build_all(fake_stack(), sync.read_agents(up, ".claude/agents"), out.parent)
            self.assertFalse((out / "agents" / "old-role").exists())


if __name__ == "__main__":
    unittest.main()
