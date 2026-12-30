from signup import can_join

assert can_join(39), "第 40 人報不到"
assert not can_join(40), "第 41 人也進來了"
print("兩題都對")