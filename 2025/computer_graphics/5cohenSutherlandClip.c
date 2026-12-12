#include <graphics.h>
#include <conio.h>
#include <stdio.h>

// Define region codes
#define INSIDE 0  // 0000
#define LEFT   1  // 0001
#define RIGHT  2  // 0010
#define BOTTOM 4  // 0100
#define TOP    8  // 1000

// Clipping window boundaries
int xmin = 100, ymin = 100, xmax = 300, ymax = 200;

// Function to compute region code for a point (x, y)
int computeCode(int x, int y) {
    int code = INSIDE;

    if (x < xmin) code |= LEFT;
    else if (x > xmax) code |= RIGHT;
    if (y < ymin) code |= BOTTOM;
    else if (y > ymax) code |= TOP;

    return code;
}

// Cohen-Sutherland Line Clipping Function
void cohenSutherlandClip(int x1, int y1, int x2, int y2) {
    int code1 = computeCode(x1, y1);
    int code2 = computeCode(x2, y2);
    int accept = 0;

    while (1) {
        if ((code1 == 0) && (code2 == 0)) {
            // Both endpoints inside
            accept = 1;
            break;
        } else if (code1 & code2) {
            // Both endpoints share an outside zone — trivial reject
            break;
        } else {
            // Some segment is outside
            int code_out;
            int x, y;

            // Choose an endpoint outside the window
            if (code1 != 0)
                code_out = code1;
            else
                code_out = code2;

            // Find intersection point
            if (code_out & TOP) {
                x = x1 + (x2 - x1) * (ymax - y1) / (y2 - y1);
                y = ymax;
            } else if (code_out & BOTTOM) {
                x = x1 + (x2 - x1) * (ymin - y1) / (y2 - y1);
                y = ymin;
            } else if (code_out & RIGHT) {
                y = y1 + (y2 - y1) * (xmax - x1) / (x2 - x1);
                x = xmax;
            } else if (code_out & LEFT) {
                y = y1 + (y2 - y1) * (xmin - x1) / (x2 - x1);
                x = xmin;
            }

            // Replace outside point with intersection
            if (code_out == code1) {
                x1 = x;
                y1 = y;
                code1 = computeCode(x1, y1);
            } else {
                x2 = x;
                y2 = y;
                code2 = computeCode(x2, y2);
            }
        }
    }

    // Draw the clipped line
    if (accept) {
        setcolor(RED);
        line(x1, y1, x2, y2);
    }
}

void main() {
    int gd = DETECT, gm;
    int x1 = 50, y1 = 120, x2 = 350, y2 = 180;

    initgraph(&gd, &gm, "C:\\TURBOC3\\BGI");

    // Draw clipping rectangle
    setcolor(YELLOW);
    rectangle(xmin, ymin, xmax, ymax);

    // Draw original line
    setcolor(WHITE);
    line(x1, y1, x2, y2);

    // Perform Cohen-Sutherland clipping
    cohenSutherlandClip(x1, y1, x2, y2);

    getch();
    closegraph();
}
