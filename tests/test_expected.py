import json
from priorauth.models import Policy
from priorauth.reader import read_policy


def test_every_quote_is_in_the_policy():
    text = " ".join(read_policy("data/synthetic_policy_lumbar_mri.txt"))
    text = " ".join(text.split())
    policy = Policy(**json.load(open("data/expected_lumbar_mri.json")))
    criteria = [c for g in policy.groups for c in g.criteria] + policy.exclusions
    for c in criteria:
        assert " ".join(c.source_quote.split()) in text, c.id
