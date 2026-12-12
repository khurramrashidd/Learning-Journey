#include <graphics.h>
#include <conio.h>
#include <math.h>
#include <stdio.h>

#define PI 3.14159

void drawTriangle(int x[], int y[], int color) {
    setcolor(color);
    line(x[0], y[0], x[1], y[1]);
    line(x[1], y[1], x[2], y[2]);
    line(x[2], y[2], x[0], y[0]);
}

void translate(int x[], int y[], int tx, int ty) {
    int i;
    for (i = 0; i < 3; i++) {
        x[i] += tx;
        y[i] += ty;
    }
}

void scale(int x[], int y[], float sx, float sy) {
    int i;
    for (i = 0; i < 3; i++) {
        x[i] = x[0] + (x[i] - x[0]) * sx;  // Scale about point 0
        y[i] = y[0] + (y[i] - y[0]) * sy;
    }
}

void rotate(int x[], int y[], float angle) {
    int i;
    float rad = angle * PI / 180;
    int x0 = x[0], y0 = y[0];
    for (i = 0; i < 3; i++) {
        int temp_x = x[i] - x0;
        int temp_y = y[i] - y0;
        x[i] = x0 + (int)(temp_x * cos(rad) - temp_y * sin(rad));
        y[i] = y0 + (int)(temp_x * sin(rad) + temp_y * cos(rad));
    }
}

void reflectX(int x[], int y[]) {
    int i;
    for (i = 0; i < 3; i++) {
        y[i] = getmaxy() - y[i];
    }
}

void reflectY(int x[], int y[]) {
    int i;
    for (i = 0; i < 3; i++) {
        x[i] = getmaxx() - x[i];
    }
}

void main() {
    int gd = DETECT, gm;
    int x[3], y[3], choice, tx, ty;
    float sx, sy, angle;

    initgraph(&gd, &gm, "C:\\Turboc3\\BGI");

    // Original triangle points
    x[0] = 100; y[0] = 100;
    x[1] = 150; y[1] = 50;
    x[2] = 200; y[2] = 100;

    cleardevice();
    drawTriangle(x, y, WHITE); // Original triangle in white
    getch();

    printf("2D TRANSFORMATIONS:\n");
    printf("1. Translation\n2. Rotation\n3. Scaling\n4. Reflection (X-axis)\n5. Reflection (Y-axis)\n");
    printf("Enter your choice: ");
    scanf("%d", &choice);

    switch (choice) {
    case 1:
        printf("Enter translation factors tx and ty: ");
        scanf("%d%d", &tx, &ty);
        translate(x, y, tx, ty);
        break;
    case 2:
        printf("Enter angle of rotation (in degrees): ");
        scanf("%f", &angle);
        rotate(x, y, angle);
        break;
    case 3:
        printf("Enter scaling factors sx and sy: ");
        scanf("%f%f", &sx, &sy);
        scale(x, y, sx, sy);
        break;
    case 4:
        reflectX(x, y);
        break;
    case 5:
        reflectY(x, y);
        break;
    default:
        printf("Invalid choice!");
        closegraph();
        return;
    }

    drawTriangle(x, y, RED); // Transformed triangle in red

    getch();
    closegraph();
}
