from signup import can_join

assert can_join(29), "第 30 人報不到"
assert not can_join(30), "第 31 人也進來了"
print("兩題都對")