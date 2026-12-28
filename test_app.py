from app import APP_VERSION, build_payload


def test_payload():
    data = build_payload()
    assert data["version"] == APP_VERSION
    assert APP_VERSION.startswith("v"), "版本号必须以 v 开头"


if __name__ == "__main__":
    test_payload()
    print("ALL TESTS PASSED:", build_payload())
