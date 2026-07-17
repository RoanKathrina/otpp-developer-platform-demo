const items = ['Dashboard', 'Environments', 'Deployments', 'Audit Logs'];

export default function Sidebar({ activePage, onNavigate }) {
  return (
    <aside className="sidebar">
      <div className="brand">
        <div className="brand-mark" aria-hidden="true">OTPP</div>
        <div>
          <div className="brand-title">OTPP</div>
          <div className="brand-subtitle">Developer Platform</div>
        </div>
      </div>

      <nav className="nav" aria-label="Primary navigation">
        {items.map((item) => (
          <button
            key={item}
            type="button"
            className={`nav-item ${activePage === item ? 'active' : ''}`}
            onClick={() => onNavigate(item)}
          >
            <span className="nav-dot" />
            {item}
          </button>
        ))}
      </nav>

      <div className="user-card">
        <div className="avatar">RK</div>
        <div>
          <div className="user-name">Roan Kathrina</div>
          <div className="user-role">Developer</div>
        </div>
      </div>
    </aside>
  );
}
