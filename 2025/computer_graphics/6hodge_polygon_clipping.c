#include <graphics.h>
#include <conio.h>
#include <stdio.h>

#define MAX 20

struct Point {
    int x, y;
};

int xmin = 150, ymin = 100, xmax = 400, ymax = 300;

// Check if a point is inside the clipping edge
int inside(struct Point p, int edge, char boundary) {
    switch (boundary) {
        case 'l': return p.x >= edge;
        case 'r': return p.x <= edge;
        case 'b': return p.y >= edge;
        case 't': return p.y <= edge;
    }
    return 0;
}

// Compute intersection of line with clipping edge
struct Point intersection(struct Point p1, struct Point p2, int edge, char boundary) {
    struct Point p;
    float m;

    switch (boundary) {
        case 'l':
        case 'r':
            m = (float)(p2.y - p1.y) / (p2.x - p1.x);
            p.x = edge;
            p.y = p1.y + m * (edge - p1.x);
            break;
        case 'b':
        case 't':
            m = (float)(p2.x - p1.x) / (p2.y - p1.y);
            p.y = edge;
            p.x = p1.x + m * (edge - p1.y);
            break;
    }
    return p;
}

// Clip polygon against one boundary
int clipPolygon(struct Point poly[], int n, struct Point newPoly[], int edge, char boundary) {
    int i, newCount = 0;
    struct Point curr, prev;
    int currIn, prevIn;
    struct Point intersect;

    for (i = 0; i < n; i++) {
        curr = poly[i];
        prev = poly[(i - 1 + n) % n];

        currIn = inside(curr, edge, boundary);
        prevIn = inside(prev, edge, boundary);

        if (prevIn && currIn) {
            newPoly[newCount++] = curr;
        }
        else if (prevIn && !currIn) {
            intersect = intersection(prev, curr, edge, boundary);
            newPoly[newCount++] = intersect;
        }
        else if (!prevIn && currIn) {
            intersect = intersection(prev, curr, edge, boundary);
            newPoly[newCount++] = intersect;
            newPoly[newCount++] = curr;
        }
    }
    return newCount;
}

// Draw polygon
void drawPolygon(struct Point poly[], int n, int color) {
    int i;
    setcolor(color);
    for (i = 0; i < n; i++) {
        line(poly[i].x, poly[i].y, poly[(i + 1) % n].x, poly[(i + 1) % n].y);
    }
}

// Main function
void main() {
    int gd = DETECT, gm;
    struct Point poly[MAX] = {
        {100, 150},
        {200, 50},
        {300, 100},
        {350, 200},
        {250, 300},
        {150, 350}
    };
    struct Point temp1[MAX], temp2[MAX];
    int n = 6, newCount;

    // 🚨 Adjust this path if needed based on your Turbo C setup!
    initgraph(&gd, &gm, "C:\\TURBOC3\\BGI");

    // Draw original polygon
    drawPolygon(poly, n, WHITE);

    // Draw clipping window
    setcolor(YELLOW);
    rectangle(xmin, ymin, xmax, ymax);

    // Perform clipping
    newCount = clipPolygon(poly, n, temp1, xmin, 'l');
    newCount = clipPolygon(temp1, newCount, temp2, xmax, 'r');
    newCount = clipPolygon(temp2, newCount, temp1, ymin, 'b');
    newCount = clipPolygon(temp1, newCount, temp2, ymax, 't');

    // Draw clipped polygon
    drawPolygon(temp2, newCount, RED);

    getch();
    closegraph();
}
