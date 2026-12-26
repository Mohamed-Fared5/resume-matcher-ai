from matcher.data_gen import generate_dataset


def test_reproducibility():
    run1 = generate_dataset(seed=42)
    run2 = generate_dataset(seed=42)

    assert run1 == run2


