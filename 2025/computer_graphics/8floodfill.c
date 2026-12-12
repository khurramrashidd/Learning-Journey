#include <graphics.h>
#include <conio.h>

void floodFill(int x, int y, int oldColor, int newColor) {
    if (getpixel(x, y) == oldColor) {
        putpixel(x, y, newColor);

        floodFill(x + 1, y, oldColor, newColor);
        floodFill(x - 1, y, oldColor, newColor);
        floodFill(x, y + 1, oldColor, newColor);
        floodFill(x, y - 1, oldColor, newColor);
    }
}

void main() {
    int gd = DETECT, gm;
    int seed_x, seed_y;
    int boundaryColor, fillColor;

    initgraph(&gd, &gm, "C:\\Turboc3\\BGI");

    rectangle(100, 100, 200, 200);  // Draw boundary

    getch(); // Pause to show rectangle

    // Set seed point and colors
    seed_x = 150;
    seed_y = 150;
    boundaryColor = getpixel(seed_x, seed_y);
    fillColor = RED;

    floodFill(seed_x, seed_y, boundaryColor, fillColor);

    getch();
    closegraph();
}
