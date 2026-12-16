
#include <stdio.h>
int main()
{
    int n = 5;
    for(int i = 0; i < n/2; i++)
    {
        for(int j = 0; j <= i; j++)
        {
            if(j % 2 == 0)
                printf("1 ");
            else
                printf("2 ");
        }
        printf("\n");
    }
    for(int i = n/2; i >= 0; i--)
    {
        for(int j = 0; j <= i; j++)
        {
            if(j % 2 == 0)
                printf("1 ");
            else
                printf("2 ");
        }
        printf("\n");
    }
    return 0;
}