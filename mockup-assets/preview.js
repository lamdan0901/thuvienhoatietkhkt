const liveSite = 'https://sites.google.com/view/thuvienhoatietkhkt/';
const library = liveSite + 'th%C6%B0-vi%E1%BB%87n/th%C6%B0-vi%E1%BB%87n';
const community = liveSite + 'g%C3%B3c-chia-s%E1%BA%BB';
const dragonDescription = 'Hình rồng khảm sành sứ trên ảnh bìa của thư viện';

const motifs = [
  'Họa tiết bát bửu',
  'Họa tiết động vật',
  'Họa tiết hiện tượng tự nhiên',
  'Họa tiết kết hợp',
  'Họa tiết thực vật',
];

const projects = [
  {
    title: 'Bảng ghép hình tái chế',
    material: 'Bìa carton, mẫu họa tiết, kéo, keo và màu vẽ',
    image: 'guide0',
    subject: 'Bảng ghép hình trang trí họa tiết nhiều màu',
    steps: ['Chọn một họa tiết thời Nguyễn.', 'In hoặc vẽ lại mẫu theo kích thước bảng.', 'Dán mẫu lên bìa và chia thành các mảnh ghép.', 'Cắt các mảnh, rồi thử ghép lại trên bảng nền.', 'Trang trí viền hoặc tô thêm điểm nhấn.'],
    tip: 'Để keo khô trước khi cắt để mẫu không bị xô lệch.',
  },
  {
    title: 'Đèn lồng họa tiết truyền thống',
    material: 'Que gỗ hoặc tre, giấy mờ, mẫu họa tiết, kéo, keo, dây treo, tua rua và đèn LED',
    image: 'guide1',
    subject: 'Đèn lồng có khung và các mặt giấy trang trí',
    steps: ['Dựng khung đèn hình vuông bằng que gỗ hoặc tre.', 'In hoặc vẽ họa tiết, rồi cắt các chi tiết theo mẫu.', 'Dán giấy mờ lên khung và dán họa tiết lên mặt đèn.', 'Sơn viền, chỉnh các chi tiết và gắn quai treo, tua rua.', 'Đặt đèn LED vào trong và kiểm tra ánh sáng.'],
    tip: 'Dùng đèn LED chạy pin cho đèn lồng giấy.',
  },
  {
    title: 'Móc khóa tái chế',
    material: 'Bìa, giấy màu, kéo, keo, khoen móc, hạt và dây tua',
    image: 'guide2',
    subject: 'Móc khóa nhiều màu lấy cảm hứng từ họa tiết thời Nguyễn',
    steps: ['Chọn một họa tiết từ thư viện.', 'In hoặc vẽ lên bìa, rồi cắt theo đường viền.', 'Chuẩn bị hạt và dây tua, rồi gắn vào họa tiết.', 'Lắp khoen móc ở phía trên và kiểm tra các mối nối.'],
    tip: 'Chừa khoảng cách từ lỗ móc đến mép bìa. Có thể phối họa tiết mây, hoa hoặc chữ cổ và tận dụng giấy màu còn dư.',
  },
  {
    title: 'Dấu trang hoa sen',
    material: 'Bìa hộp cũ, giấy vụn màu, kéo, keo và dây',
    image: 'bookmark',
    subject: 'Dấu trang bằng bìa với hoa sen ghép từ giấy màu',
    steps: ['Cắt bìa hộp thành một dải dài.', 'Quan sát mẫu hoa sen và vẽ dáng cánh hoa.', 'Cắt cánh và lá từ giấy vụn, rồi dán thành hình sen.', 'Ép phẳng cho keo khô và luồn dây qua đầu dấu trang.'],
    tip: 'Dùng lớp giấy mỏng để dấu trang dễ kẹp trong sách.',
  },
  {
    title: 'In họa tiết mây',
    material: 'Bìa carton, giấy đã qua sử dụng, keo và màu gốc nước',
    image: 'stamp',
    subject: 'Con dấu bìa carton và họa tiết mây in trên giấy',
    steps: ['Vẽ dáng mây đơn giản lên bìa.', 'Cắt mẫu và dán lên một miếng carton làm tay cầm.', 'Phủ một lớp màu mỏng trên mặt dấu.', 'In thử lên giấy nháp, rồi lặp lại họa tiết theo bố cục em chọn.'],
    tip: 'Chấm thử màu trước để nét mây hiện rõ.',
  },
];

const site = document.querySelector('#site');
const frame = document.querySelector('#preview-frame');
let currentPage = 'home';

function art(name, alt, className = '') {
  return `<img class="${className}" src="mockup-assets/${name}.webp" alt="${alt}" decoding="async">`;
}

function navigation() {
  const navLinks = `
    <a href="#home" data-page="home" ${currentPage === 'home' ? 'aria-current="page"' : ''}>Trang chủ</a>
    <a href="${library}">Thư viện</a>
    <a href="#workshop" data-page="workshop" ${currentPage === 'workshop' ? 'aria-current="page"' : ''}>Không gian Sáng tạo xanh</a>
    <a href="${community}">Góc chia sẻ</a>`;

  return `<header class="site-header">
    <a class="brand" href="#home" data-page="home"><span aria-hidden="true">✦</span> Thư viện họa tiết</a>
    <nav class="desktop-nav" aria-label="Điều hướng chính">${navLinks}</nav>
    <details class="mobile-nav">
      <summary aria-label="Mở menu"><span aria-hidden="true">☰</span><span>Menu</span></summary>
      <nav aria-label="Điều hướng chính">${navLinks}</nav>
    </details>
  </header>`;
}

function action(href, label, kind = 'primary', page = '') {
  return `<a class="action ${kind}" href="${href}" ${page ? `data-page="${page}"` : ''}>${label}</a>`;
}

function homePage() {
  return `<main class="home">
    <section class="hero home-hero">
      <div class="hero-copy">
        <h1>Di sản số<br><em>Sáng tạo xanh</em></h1>
        <p>Khám phá họa tiết mỹ thuật thời Nguyễn và tái hiện di sản Huế bằng vật liệu tái chế.</p>
        <div class="actions">
          ${action('#collection', 'Khám phá thư viện')}
          ${action('#workshop', 'Thử làm sản phẩm', 'secondary', 'workshop')}
        </div>
      </div>
      <div class="hero-image">
        ${art('heritage', dragonDescription, 'cover')}
        <div class="filmstrip">
          ${art('motif0', '')}
          ${art('heritage', dragonDescription)}
          ${art('motif4', '')}
        </div>
      </div>
    </section>
    <section class="section collection" id="collection">
      <div class="section-title"><h2>Năm nhóm họa tiết</h2><a class="text-link" href="${library}">Xem thư viện</a></div>
      <div class="motif-grid">
        ${motifs.map((name, index) => `<figure class="motif">
          ${art('motif' + index, name)}
          <figcaption>${name}</figcaption>
        </figure>`).join('')}
      </div>
    </section>
    <section class="section cross-link">
      <div><h2>Từ họa tiết đến sản phẩm</h2><p>Chọn một hướng dẫn và bắt đầu với vật liệu em có sẵn.</p></div>
      ${action('#workshop', 'Đến Không gian Sáng tạo xanh', 'primary', 'workshop')}
    </section>
  </main>`;
}

function projectGuide(project, index) {
  return `<article class="project" id="project-${index + 1}">
    <figure class="project-art">
      ${art(project.image, project.subject, index < 3 ? `source-image source-${index}` : 'example-image')}
      <figcaption>${index < 3 ? 'Chi tiết từ infographic hiện có' : 'Hình minh họa ý tưởng'}</figcaption>
    </figure>
    <div class="project-copy">
      <h3>${project.title}</h3>
      <p class="materials"><strong>Vật liệu</strong> ${project.material}</p>
      <details class="guide-details" ${index === 0 ? 'open' : ''}>
        <summary>Cách làm và lưu ý</summary>
        <ol>${project.steps.map(step => `<li>${step}</li>`).join('')}</ol>
        <p class="tip"><strong>Lưu ý</strong> ${project.tip}</p>
        ${index < 3 ? `<a class="text-link" href="mockup-assets/${project.image}.webp" target="_blank" rel="noopener">Xem infographic hiện có</a>` : ''}
      </details>
    </div>
  </article>`;
}

function workshopPage() {
  return `<main class="workshop">
    <section class="hero workshop-hero">
      <div class="hero-copy">
        <h1>Không gian<br><em>Sáng tạo xanh</em></h1>
        <p>Chọn một họa tiết thời Nguyễn và thử biến vật liệu có sẵn thành sản phẩm của riêng em.</p>
        <div class="actions">
          ${action('#guides', 'Xem hướng dẫn')}
          ${action('#gallery', 'Đến khu trưng bày', 'secondary')}
        </div>
      </div>
      <div class="hero-image">
        ${art('bookmark', 'Dấu trang hoa sen làm từ bìa và giấy màu', 'cover')}
        ${art('stamp', 'Con dấu bìa carton dùng để in mây', 'workshop-accent')}
        <span class="hero-caption">Hình minh họa ý tưởng</span>
      </div>
    </section>
    <section class="section guides" id="guides">
      <div class="section-title"><h2>Năm hướng dẫn thực hành</h2><a class="text-link" href="${library}">Tìm họa tiết trong thư viện</a></div>
      <nav class="guide-index" aria-label="Chọn một hướng dẫn">
        ${projects.map((project, index) => `<a href="#project-${index + 1}">${project.title} <span aria-hidden="true">↓</span></a>`).join('')}
      </nav>
      <div class="project-grid">${projects.map(projectGuide).join('')}</div>
    </section>
    <section class="section gallery" id="gallery">
      <div class="section-title"><h2>Trưng bày sản phẩm học sinh</h2></div>
      <div class="gallery-grid">
        ${projects.map((_, index) => `<figure class="gallery-slot">
          <div class="placeholder"><span aria-hidden="true">⊞</span>Ảnh sẽ được cập nhật</div>
          <figcaption>Sản phẩm ${index + 1}</figcaption>
        </figure>`).join('')}
      </div>
    </section>
  </main>`;
}

function render() {
  site.innerHTML = `${navigation()}${currentPage === 'home' ? homePage() : workshopPage()}
    <footer class="site-footer"><strong>Di sản số · Sáng tạo xanh</strong><span>Tìm hiểu di sản Huế qua họa tiết và thực hành tái chế.</span></footer>`;
  document.querySelectorAll('[data-select-page]').forEach(button => {
    button.setAttribute('aria-pressed', String(button.dataset.selectPage === currentPage));
  });
}

function setPressed(selected, selector) {
  document.querySelectorAll(selector).forEach(button => {
    button.setAttribute('aria-pressed', String(button === selected));
  });
}

document.querySelector('.controls').addEventListener('click', event => {
  const button = event.target.closest('button');
  if (!button) return;

  if (button.dataset.variant) {
    site.dataset.variant = button.dataset.variant;
    setPressed(button, '[data-variant][type="button"]');
  } else if (button.dataset.selectPage) {
    currentPage = button.dataset.selectPage;
    render();
    window.scrollTo(0, 0);
  } else if (button.dataset.device) {
    frame.dataset.device = button.dataset.device;
    setPressed(button, 'button[data-device]');
  }
});

site.addEventListener('click', event => {
  const pageLink = event.target.closest('[data-page]');
  if (!pageLink) return;
  event.preventDefault();
  currentPage = pageLink.dataset.page;
  render();
  window.scrollTo(0, 0);
  const heading = site.querySelector('h1');
  heading.tabIndex = -1;
  heading.focus({ preventScroll: true });
});

render();
