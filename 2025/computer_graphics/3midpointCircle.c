#include <graphics.h>
#include <stdio.h>
#include <math.h>

void drawCirclePoints(int xc, int yc, int x, int y) {
    putpixel(xc + x, yc + y, WHITE);
    putpixel(xc - x, yc + y, WHITE);
    putpixel(xc + x, yc - y, WHITE);
    putpixel(xc - x, yc - y, WHITE);
    putpixel(xc + y, yc + x, WHITE);
    putpixel(xc - y, yc + x, WHITE);
    putpixel(xc + y, yc - x, WHITE);
    putpixel(xc - y, yc - x, WHITE);
}

int main() {
    int gd = DETECT, gm;
    int xc, yc, r;
    int x, y, p;

    // Input center and radius
    printf("Enter center of the circle (xc, yc): ");
    scanf("%d %d", &xc, &yc);
    printf("Enter radius of the circle: ");
    scanf("%d", &r);

    // Initialize graphics mode
    initgraph(&gd, &gm, "C:\\Turboc3\\BGI");

    x = 0;
    y = r;
    p = 1 - r;

    // Draw initial points
    drawCirclePoints(xc, yc, x, y);

    while (x < y) {
        x++;
        if (p < 0) {
            p = p + 2 * x + 1;
        } else {
            y--;
            p = p + 2 * (x - y) + 1;
        }
        drawCirclePoints(xc, yc, x, y);
    }

    getch();
    closegraph();
    return 0;
}
