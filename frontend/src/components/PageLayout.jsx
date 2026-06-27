export default function PageLayout({
    title,
    subtitle,
    children
}) {
    return (
        <div className="dashboard-container">

            <div className="glass-card">

                <h1 className="dashboard-title">
                    {title}
                </h1>

                <p className="dashboard-subtitle">
                    {subtitle}
                </p>

                {children}

            </div>

        </div>
    );
}