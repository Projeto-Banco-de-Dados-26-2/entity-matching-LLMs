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


def test_soc_sec_id_is_excluded_in_dataset_config():
    cfg = yaml.safe_load((ROOT / "configs" / "datasets.yaml").read_text(encoding="utf-8"))
    assert "soc_sec_id" in cfg["schema"]["excluded_attributes"]
    assert "soc_sec_id" not in cfg["schema"]["included_attributes"]
    assert cfg["split_policy"]["entity_disjoint"] is True
