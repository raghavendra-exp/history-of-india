const fs = require('fs');

console.log('=== TESTING REVISION.HTML & REVISION.JS DOM INTERACTIONS ===\n');

// 1. Verify revision-notes.json exists and is valid
const dataRaw = fs.readFileSync('data/revision-notes.json', 'utf8');
const data = JSON.parse(dataRaw);

console.log(`Total Topics in JSON: ${data.totalTopics}`);
console.log(`Total Comparison Tables in JSON: ${data.totalTables}`);

if (data.totalTopics !== 128) {
  console.error(`FAIL: Expected 128 topics, got ${data.totalTopics}`);
  process.exit(1);
}

if (data.totalTables !== 62) {
  console.error(`FAIL: Expected 62 comparison tables, got ${data.totalTables}`);
  process.exit(1);
}

const ancCount = data.topics.filter(t => (t.era || 'ancient') === 'ancient').length;
const medCount = data.topics.filter(t => t.era === 'medieval').length;
const modCount = data.topics.filter(t => t.era === 'modern').length;
console.log(`Era Breakdown -> Ancient: ${ancCount}, Medieval: ${medCount}, Modern: ${modCount}`);
if (ancCount !== 82 || medCount !== 22 || modCount !== 24) {
  console.error('FAIL: Unexpected era breakdown counts!');
  process.exit(1);
}

// 2. Verify every single image referenced across all 128 modules exists on disk
let imgCount = 0;
data.topics.forEach(t => {
  (t.images || []).forEach(img => {
    if (!fs.existsSync(img.path)) {
      console.error(`FAIL: Missing image for Topic #${t.slNo}: ${img.path}`);
      process.exit(1);
    }
    const size = fs.statSync(img.path).size;
    if (size === 0) {
      console.error(`FAIL: Image ${img.path} is 0 bytes`);
      process.exit(1);
    }
    imgCount++;
  });
});
console.log(`✓ All ${imgCount} referenced topic images verified on disk with non-zero size!`);

// 3. Verify Topic 58 has all 6 Mauryan lithic images attached
const topic58 = data.topics.find(t => t.slNo === 58);
if (!topic58 || !topic58.images || topic58.images.length !== 6) {
  console.error('FAIL: Topic 58 does not have 6 images attached in JSON');
  process.exit(1);
}
console.log('✓ Topic 58 (Mauryan art and culture) correctly holds 6 image objects!');

// 4. Verify Pointers generation
let totalPointers = 0;
data.topics.forEach(t => {
  if (!t.pointers || t.pointers.length === 0) {
    console.error(`FAIL: Topic #${t.slNo} (${t.title}) has 0 pointers!`);
    process.exit(1);
  }
  totalPointers += t.pointers.length;
});
console.log(`✓ All 128 topics have high-yield pointers! Total pointers: ${totalPointers}`);

// 5. Verify HTML structure of revision.html
const html = fs.readFileSync('revision.html', 'utf8');
const requiredIds = [
  'siteNav',
  'breadcrumb',
  'revisionStats',
  'revisionSearchInput',
  'toggleBookmarksBtn',
  'copyAllVisibleBtn',
  'expandAllBtn',
  'collapseAllBtn',
  'printRevisionBtn',
  'categoryFilters',
  'revisionCardsGrid',
  'comparisonTablesView',
  'visualDiagramsView',
  'siteFooter'
];

requiredIds.forEach(id => {
  if (!html.includes(`id="${id}"`) && !html.includes(`id='${id}'`)) {
    console.error(`FAIL: revision.html missing element with id="${id}"`);
    process.exit(1);
  }
});
const svgCount = (html.match(/<svg /g) || []).length;
if (svgCount < 3) {
  console.error(`FAIL: Expected >=3 SVG visual schematics in revision.html, got ${svgCount}`);
  process.exit(1);
}
console.log(`✓ All ${requiredIds.length} core interactive elements and ${svgCount} inline SVG blueprints present in revision.html!`);

// 6. Verify revision.js script
const jsContent = fs.readFileSync('js/revision.js', 'utf8');
['HistoryRevision', 'init', 'render', 'formatFullNotes', 'renderComparisonTables', 'copyTopic', 'toggleBookmark', 'syncEraButtons'].forEach(fn => {
  if (!jsContent.includes(fn)) {
    console.error(`FAIL: js/revision.js missing function/identifier ${fn}`);
    process.exit(1);
  }
});
console.log('✓ js/revision.js contains all required controller methods and export hooks!');

console.log('\n=== ALL COMPLETE REVISION HUB TESTS PASSED 100%! ===');
