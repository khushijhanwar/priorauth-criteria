from priorauth.reader import read_policy


def test_reads_text_policy():
    pages = read_policy("data/synthetic_policy_lumbar_mri.txt")
    assert len(pages) == 1
    assert "Policy NH-001" in pages[0]
