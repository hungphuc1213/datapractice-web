# Expected verdict: WA
# Bug: converts after concatenating: int('120' + '35') = 12035
# Bug (vi): chuyển kiểu sau khi nối: int('120' + '35') = 12035
def add_text_numbers(a, b):
    return int(a + b)
