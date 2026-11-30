"""#include <stdio.h>

int main() {
    int i, j, k;
    int sum = 0;

    for (i = 1; i < 5; i++) {
        for (j = 1; j < 5; j++) {
            for (k = 1; k < 5; k++) {
                if (i != j && i != k && k != j) {
                    sum++;
                    printf("%d ", i * 100 + j * 10 + k);
                }
            }
        }
    }

    printf("\n一共有%d个数", sum);

    return 0;
}"""

sum=0;
for i in range(1,5):
    for j in range (1,5):
        for k in range (1,5):
            if i!=j and i!=k and j!=k:
                sum +=1;
                print(i*100+j*10+k,end=" ")
                
print(f"\n一共有{sum}个数")
