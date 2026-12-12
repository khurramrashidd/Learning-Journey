#include <stdio.h>
#include <graphics.h>
int main() {
    int gd = DETECT, gm;
    int x1, y1, x2, y2;
    int dx, dy, x, y;
    float slope;

    // Input the endpoints of the line
    printf("Enter the starting point (x1, y1): ");
    scanf("%d %d", &x1, &y1);
    printf("Enter the ending point (x2, y2): ");
    scanf("%d %d", &x2, &y2);

    // Initialize graphics mode
    initgraph(&gd, &gm, "c:\\Turboc3\\BGI");

    // DDA line generation

    // Calculate dx and dy
    dx = x2 - x1;
    dy = y2 - y1;

    // Calculate slope (m = dy/dx)
    slope = (float)dy / dx;

    // Initial point (x1, y1)
    x = x1;
    y = y1;

    // Loop through x-coordinates, incrementing by 1
    while (x <= x2 && y<= y2) {
	// Plot the current pixel
	putpixel(x, y, WHITE);
	// Increment x and calculate next y using y = y1 + m(x - x1)
	x++;
	y=y1+ (slope*(x-x1));
    }

    // Wait for user input and close the graphics window
    getch();
    closegraph();
    return 0;
}