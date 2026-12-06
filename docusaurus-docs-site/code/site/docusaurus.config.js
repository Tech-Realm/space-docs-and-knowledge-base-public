// @ts-check
/** Our Docusaurus config template (MIT). */
module.exports = {
  title: 'Product docs',
  tagline: 'How to use the product',
  url: 'https://docs.example.com',
  baseUrl: '/',
  onBrokenLinks: 'throw',
  i18n: {defaultLocale: 'en', locales: ['en']},
  presets: [['classic', {docs: {routeBasePath: 'docs', sidebarPath: require.resolve('./sidebars.js')}, blog: false, theme: {}}]],
  themeConfig: {navbar: {title: 'Product docs', items: [{type: 'docSidebar', sidebarId: 'docs', label: 'Docs', position: 'left'}]}},
};
