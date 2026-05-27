
document.addEventListener("DOMContentLoaded", function () {

    const chartElement = document.querySelector("#revenue-chart");

    if (chartElement) {

        const chartLabels = JSON.parse(chartElement.dataset.labels);
        const bookingData = JSON.parse(chartElement.dataset.bookings);
        const revenueData = JSON.parse(chartElement.dataset.revenue);

        const sales_chart_options = {
            series: [
                {
                    name: "Confirmed Bookings",
                    data: bookingData
                },
                {
                    name: "Revenue",
                    data: revenueData
                }
            ],

            chart: {
                type: "area",
                height: 380,
                toolbar: {
                    show: false
                },
                zoom: {
                    enabled: false
                }
            },

            dataLabels: {
                enabled: false
            },

            stroke: {
                curve: "smooth",
                width: 4
            },

            legend: {
                show: true,
                position: "top",
                horizontalAlign: "right"
            },

            xaxis: {
                categories: chartLabels,
                labels: {
                    style: {
                        fontSize: "13px"
                    }
                }
            },

            yaxis: [
                {
                    title: {
                        text: "Bookings"
                    }
                },
                {
                    opposite: true,
                    title: {
                        text: "Revenue (₹)"
                    }
                }
            ],

            fill: {
                type: "gradient",
                gradient: {
                    shadeIntensity: 1,
                    opacityFrom: 0.45,
                    opacityTo: 0.08,
                    stops: [0, 90, 100]
                }
            },

            tooltip: {
                shared: true,
                intersect: false,
                y: {
                    formatter: function (value) {
                        return value;
                    }
                }
            }
        };

        const sales_chart = new ApexCharts(
            chartElement,
            sales_chart_options
        );

        sales_chart.render();
    }

});