"""Run with OPENAI_API_KEY, OPENAI_ET_SKILL_ID and OPENAI_MODEL set.
Requires a current openai SDK and a model supporting hosted shell skills.
API calls incur charges. Exact-match results are conservative regression signals.
"""
import json, os
from pathlib import Path
from openai import OpenAI
client = OpenAI()
failed = 0
for line in Path(__file__).with_name('tests.jsonl').read_text().splitlines():
    case = json.loads(line)
    result = client.responses.create(
        model=os.environ['OPENAI_MODEL'],
        instructions='Kasuta eesti-keele-automaattoimetaja oskust. Tagasta ainult toimetatud tekst.',
        input=case['input'],
        tools=[{'type':'shell','environment':{'type':'container_auto','skills':[{'type':'skill_reference','skill_id':os.environ['OPENAI_ET_SKILL_ID'],'version':os.getenv('OPENAI_ET_SKILL_VERSION','1')}]}}],
    ).output_text.strip()
    ok = result == case['expected']
    failed += not ok
    print(json.dumps({'category':case['category'],'pass':ok,'actual':result,'expected':case['expected']},ensure_ascii=False))
raise SystemExit(bool(failed))
