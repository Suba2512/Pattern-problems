#include <stdio.h>
int main()
{
    int n = 5;
    for(int i = 0; i < n/2; i++)
    {
        for(int j = 1; j <= i+1; j++)
            printf("%d ", j);
        for(int j = i; j >= 1; j--)
            printf("%d ", j);
        printf("\n");
    }
    printf("1 2 3 4 1\n");
    for(int i = n/2-1; i >= 0; i--)
    {
        for(int j = 1; j <= i+1; j++)
            printf("%d ", j);
        for(int j = i; j >= 1; j--)
            printf("%d ", j);
        printf("\n");
    }
    return 0;
}