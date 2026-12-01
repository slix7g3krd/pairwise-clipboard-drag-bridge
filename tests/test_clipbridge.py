import pytest
import cross.clipbridge as mod

CASES = [
    ("clb_format_negotiate", (1,)),
    ("clb_drop_coord", (1,)),
    ("clb_seq_dedup", (1,)),
    ("clb_field_merge", (1,)),
    ("clb_thumb_fingerprint", (1,)),
    ("clb_session_owner", (1,)),
    ("load_clipbridge", (1,)),
    ("build_clipbridge", (1,)),
    ("render_clipbridge", (1,)),
    ("validate_clipbridge", (1,)),
    ("metrics_clipbridge", (1,)),
    ("audit_clipbridge", (1,)),
    ("fallback_clipbridge", (1,)),
    ("determinism_clipbridge", (1,)),
    ("replay_clipbridge", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
