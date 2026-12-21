// apps/studio/scripts/sql-text-fix.mjs - 2026-12-21: push the corrected SQL lesson / quiz texts from Git to Sanity.
// Only text fields are patched (course, order, access… stay); ifRevisionID stops if the document changed meanwhile.
//   npx sanity exec scripts/sql-text-fix.mjs --with-user-token
import {readFileSync} from 'node:fs'
import {getCliClient} from 'sanity/cli'

const client = getCliClient({apiVersion: '2024-01-01'})
const docs = readFileSync('../../build/sanity-sqlfix.ndjson', 'utf8').trim().split('\n').map((l) => JSON.parse(l))
const tx = client.transaction()
for (const d of docs) {
  const live = await client.getDocument(d._id)
  if (!live) throw new Error(`missing ${d._id}`)
  const set = d._type === 'quiz' ? {questions: d.questions} : {lessonMd: d.lessonMd, lessonMdVi: d.lessonMdVi}
  tx.patch(d._id, (p) => p.ifRevisionId(live._rev).set(set))
}
await tx.commit()
console.log(`patched ${docs.length}: ${docs.map((d) => d._id).join(', ')}`)
