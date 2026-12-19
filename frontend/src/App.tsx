import { Link, usePath } from './router.tsx'
import CoursesPage from './pages/CoursesPage.tsx'
import CoursePage from './pages/CoursePage.tsx'
import DraftPage from './pages/DraftPage.tsx'
import { OutgoingPage, SourcesPage } from './pages/OutgoingPage.tsx'
import LessonPage from './pages/LessonPage.tsx'
import ExamPage from './pages/ExamPage.tsx'
import OutlinePage from './pages/OutlinePage.tsx'
import SyllabusPage from './pages/SyllabusPage.tsx'
import TemplatesPage, { TemplatePage } from './pages/TemplatesPage.tsx'

function Screen({ path }: { path: string }) {
  const syllabus = path.match(/^\/courses\/(\d+)\/syllabus\/?$/)
  if (syllabus) return <SyllabusPage key={syllabus[1]} courseId={Number(syllabus[1])} />
  const outlines = path.match(/^\/courses\/(\d+)\/outlines\/?$/)
  if (outlines) return <OutlinePage key={outlines[1]} courseId={Number(outlines[1])} />
  const course = path.match(/^\/courses\/(\d+)\/?$/)
  if (course) return <CoursePage id={Number(course[1])} />
  const draft = path.match(/^\/lessons\/(\d+)\/draft\/?$/)
  if (draft) return <DraftPage key={draft[1]} lessonId={Number(draft[1])} />
  if (path === '/outgoing' || path === '/outgoing/') return <OutgoingPage />
  if (path === '/sources' || path === '/sources/') return <SourcesPage />
  const lesson = path.match(/^\/lessons\/(\d+)\/?$/)
  if (lesson) return <LessonPage id={Number(lesson[1])} />
  const exam = path.match(/^\/exams\/(\d+)\/?$/)
  if (exam) return <ExamPage id={Number(exam[1])} />
  const template = path.match(/^\/templates\/([a-z0-9_]+)\/?$/)
  if (template) return <TemplatePage key={template[1]} id={template[1]} />
  if (path === '/templates' || path === '/templates/') return <TemplatesPage />
  if (path === '/' || path === '/courses') return <CoursesPage />
  return (
    <section>
      <h1>Page not found</h1>
      <p>
        <Link href="/">Back to courses</Link>
      </p>
    </section>
  )
}

export default function App() {
  const path = usePath()
  return (
    <>
      <a className="skip" href="#main">
        Skip to content
      </a>
      <header className="bar">
        <Link href="/" className="brand">
          Lessons
        </Link>
        <nav aria-label="Main">
          <Link href="/" aria-current={path === '/' ? 'page' : undefined}>
            Courses
          </Link>
          <Link href="/templates" aria-current={path.startsWith('/templates') ? 'page' : undefined}>
            Problem templates
          </Link>
          <Link href="/sources" aria-current={path.startsWith('/sources') ? 'page' : undefined}>
            Sources
          </Link>
          <Link href="/outgoing" aria-current={path.startsWith('/outgoing') ? 'page' : undefined}>
            Outgoing log
          </Link>
        </nav>
      </header>
      <main id="main" tabIndex={-1}>
        <Screen path={path} />
      </main>
    </>
  )
}
