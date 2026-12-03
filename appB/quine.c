#include <stdio.h>
char *L[] = {
"#include <stdio.h>",
"char *L[] = {",
"0};",
"int main(void) {",
"    int i;",
"    for (i = 0; i < 2; i++)",
"        puts(L[i]);",
"    for (i = 0; L[i]; i++) {",
"        putchar(34);",
"        fputs(L[i], stdout);",
"        putchar(34);",
"        putchar(44);",
"        putchar(10);",
"    }",
"    for (i = 2; L[i]; i++)",
"        puts(L[i]);",
"    return 0;",
"}",
0};
int main(void) {
    int i;
    for (i = 0; i < 2; i++)
        puts(L[i]);
    for (i = 0; L[i]; i++) {
        putchar(34);
        fputs(L[i], stdout);
        putchar(34);
        putchar(44);
        putchar(10);
    }
    for (i = 2; L[i]; i++)
        puts(L[i]);
    return 0;
}
