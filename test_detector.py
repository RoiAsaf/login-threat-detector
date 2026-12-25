from detector import analyze


def test_one_mistake_is_not_an_attack():
    lines = [
        "08:55:12 yossi 192.168.1.20 FAILED",
        "08:55:30 yossi 192.168.1.20 SUCCESS",
    ]
    assert analyze(lines) == []


def test_spraying_is_detected():
    lines = [
        "10:15:01 noa 198.51.100.23 FAILED",
        "10:15:04 amit 198.51.100.23 FAILED",
        "10:15:07 lior 198.51.100.23 FAILED",
    ]
    assert analyze(lines) == ["SPRAYING: 198.51.100.23 tried 3 different users"]
    