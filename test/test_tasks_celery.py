from tasks import somar, fatorial

def test_somar():
    result = somar.apply(args=(5, 3)).get()
    assert result == 8

def test_fatorial():
    result = fatorial.apply(args=(5,)).get()
    assert result == 120