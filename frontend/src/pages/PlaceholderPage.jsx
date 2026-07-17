export default function PlaceholderPage({ title }) {
  return (
    <>
      <header className="page-header">
        <div>
          <p className="eyebrow">OTPP Developer Platform</p>
          <h1>{title}</h1>
          <p className="page-subtitle">This page is intentionally empty for the current dashboard milestone.</p>
        </div>
      </header>
      <section className="placeholder-panel">
        <div className="placeholder-icon">{title.charAt(0)}</div>
        <h2>{title} page coming next</h2>
        <p>The navigation and page boundary are ready. Functionality will be added in the next iteration.</p>
      </section>
    </>
  );
}
