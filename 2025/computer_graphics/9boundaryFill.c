#include <graphics.h>
#include <conio.h>

// 4-connected boundary fill algorithm
void boundaryFill(int x, int y, int fillColor, int boundaryColor) {
    int currentColor = getpixel(x, y);

    if (currentColor != boundaryColor && currentColor != fillColor) {
        putpixel(x, y, fillColor);

        boundaryFill(x + 1, y, fillColor, boundaryColor);
        boundaryFill(x - 1, y, fillColor, boundaryColor);
        boundaryFill(x, y + 1, fillColor, boundaryColor);
        boundaryFill(x, y - 1, fillColor, boundaryColor);
    }
}

void main() {
    int gd = DETECT, gm;
    int seed_x, seed_y;
    int boundaryColor, fillColor;

    initgraph(&gd, &gm, "C:\\Turboc3\\BGI");

    // Draw a circle as a boundary
    circle(200, 200, 50);

    getch(); // Pause to view shape

    seed_x = 200;
    seed_y = 200;
    boundaryColor = WHITE;   // Circle boundary is white by default
    fillColor = RED;

    boundaryFill(seed_x, seed_y, fillColor, boundaryColor);

    getch();
    closegraph();
}
