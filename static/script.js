let chartInstance = null;

document.getElementById('statsForm').addEventListener('submit', async (e) => {
    e.preventDefault();

    const userId = document.getElementById('userId').value.trim();
    if (!userId) return;

    const btn = document.getElementById('searchBtn');
    const errorDiv = document.getElementById('errorMessage');
    const chartContainer = document.getElementById('chartContainer');

    // Reset State
    errorDiv.style.display = 'none';
    chartContainer.style.display = 'none';
    btn.classList.add('loading');
    btn.disabled = true;

    try {
        const response = await fetch(`/api/stats/${userId}`);
        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || 'Failed to fetch data');
        }

        renderChart(data.labels, data.data);
        chartContainer.style.display = 'block';
        chartContainer.scrollIntoView({ behavior: 'smooth', block: 'center' });

    } catch (err) {
        errorDiv.textContent = err.message;
        errorDiv.style.display = 'block';
    } finally {
        btn.classList.remove('loading');
        btn.disabled = false;
    }
});

function renderChart(labels, dataPoints) {
    const ctx = document.getElementById('statsChart').getContext('2d');

    if (chartInstance) {
        chartInstance.destroy();
    }

    // Chart.js Configuration
    chartInstance = new Chart(ctx, {
        type: 'bar', // Can be 'line' or 'bar'
        data: {
            labels: labels,
            datasets: [{
                label: 'Problems Solved',
                data: dataPoints,
                backgroundColor: 'rgba(56, 189, 248, 0.5)',
                borderColor: '#38bdf8',
                borderWidth: 2,
                borderRadius: 4,
                hoverBackgroundColor: '#38bdf8'
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: {
                    labels: { color: '#94a3b8' }
                }
            },
            scales: {
                y: {
                    beginAtZero: true,
                    grid: { color: 'rgba(255, 255, 255, 0.05)' },
                    ticks: { color: '#94a3b8' }
                },
                x: {
                    grid: { display: false },
                    ticks: { color: '#94a3b8' }
                }
            }
        }
    });
}
