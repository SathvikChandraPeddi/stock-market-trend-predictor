document.addEventListener('DOMContentLoaded', () => {
    const stockSelector = document.getElementById('stock-selector');
    const loadingIndicator = document.getElementById('loading-indicator');
    
    // Initial Load
    fetchData(stockSelector.value);
    
    // Change Listener
    stockSelector.addEventListener('change', (e) => {
        fetchData(e.target.value);
    });
    
    async function fetchData(ticker) {
        loadingIndicator.classList.remove('hidden');
        
        try {
            const response = await fetch(`/api/stock-data/${ticker}`);
            const data = await response.json();
            
            if(data.error) {
                console.error(data.error);
                alert("Error fetching data: " + data.error);
                return;
            }
            
            updateKPIs(data.historical.summary);
            updateHistoricalChart(data.historical, ticker);
            updatePredictionChart(data.predictions, ticker);
            updateMetrics(data.predictions.metrics);
            updateInsight(data.predictions.insight);
            
        } catch (err) {
            console.error("Failed to fetch data", err);
        } finally {
            loadingIndicator.classList.add('hidden');
        }
    }
    
    function updateKPIs(summary) {
        document.getElementById('kpi-current').innerText = `$${summary.current.toFixed(2)}`;
        document.getElementById('kpi-highest').innerText = `$${summary.highest.toFixed(2)}`;
        document.getElementById('kpi-lowest').innerText = `$${summary.lowest.toFixed(2)}`;
        document.getElementById('kpi-average').innerText = `$${summary.average.toFixed(2)}`;
    }
    
    function updateMetrics(metrics) {
        document.getElementById('metric-rmse').innerText = metrics.rmse;
        document.getElementById('metric-mae').innerText = metrics.mae;
        document.getElementById('metric-train').innerText = metrics.train_loss;
        document.getElementById('metric-val').innerText = metrics.val_loss;
    }
    
    function updateInsight(insightText) {
        document.getElementById('ai-insight-text').innerText = insightText;
    }
    
    function updateHistoricalChart(historical, ticker) {
        const trace = {
            x: historical.dates,
            y: historical.prices,
            type: 'scatter',
            mode: 'lines',
            name: 'Close Price',
            line: {
                color: '#00f0ff',
                width: 2
            },
            fill: 'tozeroy',
            fillcolor: 'rgba(0, 240, 255, 0.05)'
        };
        
        const layout = getCommonLayout(`Historical Price - ${ticker}`);
        
        Plotly.newPlot('historical-chart', [trace], layout, {responsive: true});
    }
    
    function updatePredictionChart(predictions, ticker) {
        const actualTrace = {
            x: predictions.actual.dates,
            y: predictions.actual.prices,
            type: 'scatter',
            mode: 'lines',
            name: 'Actual Price',
            line: { color: '#8b949e', width: 2 }
        };
        
        const predictedTrace = {
            x: predictions.predicted.dates,
            y: predictions.predicted.prices,
            type: 'scatter',
            mode: 'lines',
            name: 'Predicted (Train/Val)',
            line: { color: '#00f0ff', width: 2, dash: 'dot' }
        };
        
        const forecastTrace = {
            x: predictions.forecast.dates,
            y: predictions.forecast.prices,
            type: 'scatter',
            mode: 'lines',
            name: '7-Day Forecast',
            line: { color: '#3fb950', width: 3 }
        };
        
        const layout = getCommonLayout(`LSTM Forecast - ${ticker}`);
        
        Plotly.newPlot('prediction-chart', [actualTrace, predictedTrace, forecastTrace], layout, {responsive: true});
    }
    
    function getCommonLayout(title) {
        return {
            title: {
                text: title,
                font: { color: '#e6edf3', family: 'Inter' }
            },
            paper_bgcolor: 'transparent',
            plot_bgcolor: 'transparent',
            font: { color: '#8b949e', family: 'Inter' },
            xaxis: {
                showgrid: true,
                gridcolor: 'rgba(255,255,255,0.05)',
                zeroline: false
            },
            yaxis: {
                showgrid: true,
                gridcolor: 'rgba(255,255,255,0.05)',
                zeroline: false,
                tickprefix: '$'
            },
            margin: { t: 40, r: 20, b: 40, l: 60 },
            legend: {
                orientation: 'h',
                y: -0.2,
                font: { color: '#e6edf3' }
            }
        };
    }
});
