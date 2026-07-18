from predict_machine import create_machine_input, FEATURE_NAMES

def test_machine_input_columns():
    frame=create_machine_input(70,12,220,1.5,1500,5)
    assert list(frame.columns)==FEATURE_NAMES
    assert len(frame)==1
