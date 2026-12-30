with open("unicodeList.txt", "w", encoding="utf-8") as infile:
    for i in range(63744, 65536):
        print(i, chr(i))
        # if not i >= 55292 and i <= 63743:
        #     print(i, chr(i))
        # else:
        #     pass
        # if i == 55297:
        #     pass
        # else:
        #     infile.write(chr(i))