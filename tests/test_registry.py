from audiocleaner.effects.registry import create_effect


def test_create_mouth_click_effect():

    effect = create_effect(
        "mouth_clicks_noop"
    )

    assert effect is not None