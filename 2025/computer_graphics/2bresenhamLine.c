#include <graphics.h>
#include <stdio.h>
#include <math.h>

int main() {
    int gd = DETECT, gm;
    int x1, y1, x2, y2;
    int dx, dy, p, x, y;
    int i;
    int xIncrement, yIncrement;

    // Input points
    printf("Enter the starting point (x1, y1): ");
    scanf("%d %d", &x1, &y1);
    printf("Enter the ending point (x2, y2): ");
    scanf("%d %d", &x2, &y2);

    // Initialize graphics
    initgraph(&gd, &gm, "C:\\Turboc3\\BGI");

    dx = abs(x2 - x1);
    dy = abs(y2 - y1);
    x = x1;
    y = y1;

    xIncrement = (x2 > x1) ? 1 : -1;
    yIncrement = (y2 > y1) ? 1 : -1;

    // Case for slope < 1
    if (dx > dy) {
        p = 2 * dy - dx;
        for (i = 0; i <= dx; i++) {
            putpixel(x, y, WHITE);
            x += xIncrement;
            if (p < 0) {
                p += 2 * dy;
            } else {
                y += yIncrement;
                p += 2 * (dy - dx);
            }
        }
    }
    // Case for slope >= 1
    else {
        p = 2 * dx - dy;
        for (i = 0; i <= dy; i++) {
            putpixel(x, y, WHITE);
            y += yIncrement;
            if (p < 0) {
                p += 2 * dx;
            } else {
                x += xIncrement;
                p += 2 * (dx - dy);
            }
        }
    }

    getch();
    closegraph();
    return 0;
}
