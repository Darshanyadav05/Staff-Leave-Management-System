const canvas = document.getElementById("leaveChart");
const ctx = canvas.getContext("2d");

// Canvas size
canvas.width = 220;
canvas.height = 220;

// Center and radius
const centerX = canvas.width / 2;
const centerY = canvas.height / 2;
const outerRadius = 85;
const innerRadius = 50;

const data = [
    approvedMonth,
    pendingMonth,
    rejectedMonth
];

const colors = [
    "#22c55e", // Green
    "#f59e0b", // Orange
    "#ef4444"  // Red
];

const total = data.reduce((a, b) => a + b, 0);

let startAngle = -Math.PI / 2;

// Draw doughnut
data.forEach((value, index) => {
    if (value === 0) return;

    const sliceAngle = (value / total) * 2 * Math.PI;

    ctx.beginPath();
    ctx.arc(
        centerX,
        centerY,
        outerRadius,
        startAngle,
        startAngle + sliceAngle
    );
    ctx.arc(
        centerX,
        centerY,
        innerRadius,
        startAngle + sliceAngle,
        startAngle,
        true
    );
    ctx.closePath();

    ctx.fillStyle = colors[index];
    ctx.fill();

    startAngle += sliceAngle;
});

// White center
ctx.beginPath();
ctx.arc(centerX, centerY, innerRadius, 0, Math.PI * 2);
ctx.fillStyle = "#ffffff";
ctx.fill();

// Total number
ctx.fillStyle = "#222";
ctx.font = "bold 34px Segoe UI";
ctx.textAlign = "center";
ctx.textBaseline = "middle";
ctx.fillText(totalMonth, centerX, centerY - 12);

// "Total" text
ctx.font = "20px Segoe UI";
ctx.fillStyle = "#666";
ctx.fillText("Total", centerX, centerY + 20);