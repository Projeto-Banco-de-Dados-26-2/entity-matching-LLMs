from pathlib import Path
import yaml


ROOT = Path(__file__).resolve().parents[1]


def test_package_imports():
    import src
    import src.baselines
    import src.data_gen
    import src.evaluation
    import src.llm
    import src.serialization

    assert src is not None


def test_config_scaffolds_are_valid_yaml():
    for name in ("datasets.yaml", "models.yaml", "prompts.yaml"):
        cfg_path = ROOT / "configs" / name
        assert cfg_path.exists(), f"Missing config file: {cfg_path}"
        data = yaml.safe_load(cfg_path.read_text(encoding="utf-8"))
        assert isinstance(data, dict) and len(data) > 0


def test_dataset_protocol_invariants():
    cfg = yaml.safe_load((ROOT / "configs" / "datasets.yaml").read_text(encoding="utf-8"))
    # Shared upstream blocking and entity-disjoint splits must be enforced
    assert cfg["blocking_protocol"]["shared_upstream_blocking"] is True
    assert cfg["blocking_protocol"]["report_blocking_metrics"] is True
    assert cfg["split_policy"]["entity_disjoint"] is True
    # Unique IDs (CPF / soc_sec_id) must be excluded to prevent trivial matching
    br_schema = cfg["synthetic_block_br"]["schema"]
    assert "cpf" in br_schema["excluded_attributes"]
    assert "soc_sec_id" in br_schema["excluded_attributes"]
    assert "cpf" not in br_schema["included_attributes"]
    assert "soc_sec_id" not in br_schema["included_attributes"]
    # Both public and synthetic blocks must be defined
    assert "febrl4_public" in cfg["public_block"]
    assert "wdc_products_public" in cfg["public_block"]
