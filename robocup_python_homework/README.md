# RoboCup 视觉组 Python 作业（打勾题目）

本目录包含截图中所有打勾题目，共 16 题，每题一个独立的 `.py` 文件。
所有代码只使用 Python 标准库，没有第三方依赖。

## 文件对照

| 序号 | 文件 | 对应原题 |
| --- | --- | --- |
| 01 | `01_three_digit_numbers.py` | 第1天 第1题：组成三位数 |
| 02 | `02_sort_three_numbers.py` | 第1天 第2题：排序 |
| 03 | `03_fibonacci_20.py` | 第1天 第3题：斐波那契数列 |
| 04 | `04_digit_count_and_reverse.py` | 第3题：数字位数 |
| 05 | `05_palindrome.py` | 第4题：回文数 |
| 06 | `06_find_list_bug.py` | 第6题：找bug |
| 07 | `07_last_remaining.py` | 第7题：最后剩下谁 |
| 08 | `08_random_number_file.py` | 第3题：随机数文件 |
| 09 | `09_create_img_files.py` | 第4题：创建顺序文件 |
| 10 | `10_rename_files.py` | 第5题：文件改名 |
| 11 | `11_second_column_stats.py` | 第7天 第1题：文件输入 |
| 12 | `12_file_copy.py` | 第7天 第2题：文件复制 |
| 13 | `13_add_python_to_file.py` | 第7天 第3题：文件修改 |
| 14 | `14_compare_files.py` | 第7天 第4题：文件对比 |
| 15 | `15_batch_create_and_rename.py` | 第7天 第5题：文件批量创建 |
| 16 | `16_class_inheritance.py` | 第3题：类的继承与魔术方法 |

## 运行说明

在终端进入本目录后运行，例如：

```bash
python 01_three_digit_numbers.py
```

生成的文件都在本目录下。存在先后依赖的题目如下：

- 第 10 题使用第 9 题生成的 `img` 目录，先运行 09，再运行 10。
- 第 12 题生成 `test.txt` 和 `copy_test.txt`。
- 第 13 题修改第 12 题生成的 `test.txt`，先运行 12，再运行 13。
- 第 14 题比较 `test.txt` 和 `copy_test.txt`。在运行第 13 题之前两者相同；
  运行第 13 题之后，首行和文件末尾会不同。
- 第 15 题会重新创建 `test` 目录，直接运行即可。

第 6 题的文件开头用注释给出了原代码的错误原因和改正思路，并输出了修正后的列表。
第 15 题按题目字面要求，把 `-python` 追加到完整文件名末尾（例如
`file_1.txt-python`）。
