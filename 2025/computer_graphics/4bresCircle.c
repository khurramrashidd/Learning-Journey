#include <graphics.h>
#include <stdio.h>
#include <math.h>

void drawCirclePoints(int xc, int yc, int x, int y) {
    // Using circle symmetry to plot all eight points for a given (x, y)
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
    int xc, yc, r;  // Center coordinates and radius
    int x, y, p;

    // Input center and radius from the user
    printf("Enter center of the circle (xc, yc): ");
    scanf("%d %d", &xc, &yc);
    printf("Enter radius of the circle: ");
    scanf("%d", &r);

    // Initialize graphics mode with the BGI driver
    initgraph(&gd, &gm, "C:\\Turboc3\\BGI");

    // Initialize starting point and decision parameter
    x = 0;
    y = r;
    p = 1 - r;

    // Draw the initial circle points
    drawCirclePoints(xc, yc, x, y);

    // Use the midpoint circle algorithm to plot points from 0 to 45 degrees,
    // reflecting them to other octants
    while (x < y) {
        x++; 
        if (p < 0) {
            // Choose the East pixel
            p = p + 2 * x + 1;
        } else {
            // Choose the South-East pixel
            y--;
            p = p + 2 * (x - y) + 1;
        }
        drawCirclePoints(xc, yc, x, y);
    }

    // Wait for a keypress and then close the graphics window
    getch();
    closegraph();
    return 0;
}
