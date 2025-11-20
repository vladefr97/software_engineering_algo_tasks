from tasks.data_stuctures.stack_max.solution import StackMax

def test_stackmax():
    stack = StackMax()
    assert stack.solution("get_max") == "None"
    assert stack.solution("pop") == "error"

    stack.solution("push 5")
    assert stack.solution("get_max") == 5

    stack.solution("push 1")
    stack.solution("push 7")
    assert stack.solution("get_max") == 7

    stack.solution("pop")
    stack.solution("pop")
    assert stack.solution("get_max") == 5