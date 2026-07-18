const centerText = {
    id: 'centerText',

    afterDraw(chart) {
        const { ctx } = chart;

        const x = chart.getDatasetMeta(0).data[0].x;
        const y = chart.getDatasetMeta(0).data[0].y;

        ctx.save();

        ctx.font = "bold 32px Arial";
        ctx.fillStyle = "#111";
        ctx.textAlign = "center";
        ctx.fillText(totalMonth, x, y - 5);

        ctx.font = "16px Arial";
        ctx.fillStyle = "#666";
        ctx.fillText("Total", x, y + 20);

        ctx.restore();
    }
};

new Chart(document.getElementById('leaveChart'), {

    type: 'doughnut',

    data: {
        labels: ['Approved', 'Pending', 'Rejected'],
        datasets: [{
            data: [
                approvedMonth,
                pendingMonth,
                rejectedMonth
            ],
            backgroundColor: [
                '#22c55e',
                '#f59e0b',
                '#ef4444'
            ],
            borderWidth: 0
        }]
    },

    options: {
        cutout: '70%',
        plugins: {
            legend: {
                display: false
            }
        }
    },

    plugins: [centerText]

});