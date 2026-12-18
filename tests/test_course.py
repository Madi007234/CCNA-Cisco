import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from urllib.parse import unquote

from ccna.cli import ROOT
from ccna.grade import load_lab, score_lab, read_json, validate_quiz
from ccna.ios import parse

def cli(*args, input=None):
    return subprocess.run([sys.executable,"-m","ccna",*map(str,args)],cwd=ROOT,
                          input=input,capture_output=True,encoding="utf-8",
                          env={**__import__("os").environ,"PYTHONUTF8":"1"},timeout=15)

class CourseTest(unittest.TestCase):
    def test_all_labs_full_marks_and_starters_partial(self):
        paths=sorted((ROOT/"labs").glob("*/lab.json"))
        self.assertGreaterEqual(len(paths),6)
        for path in paths:
            with self.subTest(lab=path.parent.name):
                data=load_lab(ROOT,path.parent.name)
                demo=score_lab(data,path.parent/"examples")
                starter=score_lab(data,path.parent/"starter")
                self.assertEqual(demo["earned"],demo["possible"])
                self.assertLess(starter["earned"],demo["possible"])
                self.assertEqual([], [note for d in demo["devices"] for note in d["notes"]])
                self.assertTrue((path.parent/"README.md").is_file())

    def test_curriculum(self):
        for name,n in (("itn",17),("ensa",14)):
            ids=[int(p.name[:2]) for p in sorted((ROOT/"course"/name).glob("[0-9]*.md"))]
            self.assertEqual(ids,list(range(1,n+1)))

    def test_assessments_valid(self):
        quizzes=sorted((ROOT/"course"/"assessments").glob("*.json"))
        self.assertGreaterEqual(len(quizzes),12)
        for path in quizzes:
            with self.subTest(quiz=path.stem):
                validate_quiz(read_json(path))

    def test_markdown_local_links(self):
        for path in ROOT.rglob("*.md"):
            with self.subTest(file=path.relative_to(ROOT)):
                for link in re.findall(r"\]\(([^\s)]+)\)",path.read_text(encoding="utf-8")):
                    if link.startswith(("#","http://","https://","mailto:")):
                        continue
                    target=unquote(link.split("#",1)[0])
                    self.assertTrue((path.parent/target).exists(),f"Broken link: {link}")

    def test_cli_grade_json_and_failure(self):
        with tempfile.TemporaryDirectory() as work:
            out=Path(work)/"score.json"
            r=cli("grade","router-dual-stack",ROOT/"labs/router-dual-stack/examples","--json",out)
            self.assertEqual(r.returncode,0,r.stderr)
            doc=json.loads(out.read_text(encoding="utf-8"))
            self.assertEqual(doc["earned"],doc["possible"])
            self.assertEqual(cli("grade","router-dual-stack",work).returncode,1)
            self.assertEqual(cli("grade","../evil",work).returncode,2)

    def test_cli_numbered_answer_file(self):
        source=ROOT/"course/assessments/itn-addressing.json"
        answers={q["id"]:q["correct"]+1 for q in validate_quiz(read_json(source))}
        with tempfile.TemporaryDirectory() as work:
            path=Path(work)/"answers.json"
            path.write_text(json.dumps(answers),encoding="utf-8")
            self.assertEqual(cli("quiz","itn-addressing","--answers",path).returncode,0)
            path.write_text("{}",encoding="utf-8")
            self.assertEqual(cli("quiz","itn-addressing","--answers",path).returncode,1)

    def test_console_saves_commands_and_keeps_placeholders_local(self):
        with tempfile.TemporaryDirectory() as work:
            response=cli("console","router-dual-stack","R1","--output",work,
                         input="enable\nconfigure terminal\ninterface Gi0/0\n"
                               "ip address 192.168.10.1 255.255.255.0\nno shutdown\n:grade\n:save\n:quit\n")
            self.assertEqual(response.returncode,0,response.stderr)
            cfg=parse((Path(work)/"R1.cfg").read_text(encoding="utf-8"))
            self.assertTrue(cfg.has("interface Gi0/0","no shutdown"))
            self.assertIn("[FIX]",response.stdout)
            self.assertIn("Сохранено",response.stdout)

    def test_acl_reversed_order_loses_marks(self):
        path=ROOT/"labs/ipv4-acl"
        text=(path/"examples/R1.cfg").read_text(encoding="utf-8")
        data=load_lab(ROOT,"ipv4-acl")
        lines=text.splitlines()
        i=next(i for i,line in enumerate(lines) if line.lstrip().startswith("deny tcp"))
        lines[i],lines[i+1]=lines[i+1],lines[i]
        with tempfile.TemporaryDirectory() as work:
            p=Path(work)
            (p/"R1.cfg").write_text("\n".join(lines),encoding="utf-8")
            result=score_lab(data,p)
        self.assertLess(result["earned"],result["possible"])
