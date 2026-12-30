import { Link, usePath } from './router.tsx'
import CoursesPage from './pages/CoursesPage.tsx'
import CoursePage from './pages/CoursePage.tsx'
import DraftPage from './pages/DraftPage.tsx'
import { OutgoingPage, SourcesPage } from './pages/OutgoingPage.tsx'
import LessonPage from './pages/LessonPage.tsx'
import { LessonQuestionsPage, RatePage } from './pages/QuestionsPage.tsx'
import { QuizPage, TosPage } from './pages/QuizPage.tsx'
import { VideosPage } from './pages/VideosPage.tsx'
import LibraryPage, { CitationCheckPage, LessonPagesPage, LibraryDocPage } from './pages/LibraryPage.tsx'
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
  const vids = path.match(/^\/lessons\/(\d+)\/videos\/?$/)
  if (vids) return <VideosPage key={vids[1]} lessonId={Number(vids[1])} />
  const quiz = path.match(/^\/lessons\/(\d+)\/quiz\/?$/)
  if (quiz) return <QuizPage key={quiz[1]} lessonId={Number(quiz[1])} />
  const tos = path.match(/^\/courses\/(\d+)\/tos\/?$/)
  if (tos) return <TosPage key={tos[1]} courseId={Number(tos[1])} />
  const lq = path.match(/^\/lessons\/(\d+)\/questions\/?$/)
  if (lq) return <LessonQuestionsPage key={lq[1]} lessonId={Number(lq[1])} />
  const lr = path.match(/^\/lessons\/(\d+)\/rate\/?$/)
  if (lr) return <RatePage key={lr[1]} lessonId={Number(lr[1])} />
  if (path === '/questions' || path === '/questions/') return <RatePage />
  const pages = path.match(/^\/lessons\/(\d+)\/pages\/?$/)
  if (pages) return <LessonPagesPage key={pages[1]} lessonId={Number(pages[1])} />
  const libdoc = path.match(/^\/library\/(\d+)\/?$/)
  if (libdoc) return <LibraryDocPage key={libdoc[1]} id={Number(libdoc[1])} />
  if (path === '/library' || path === '/library/') return <LibraryPage />
  if (path === '/citation-check' || path === '/citation-check/') return <CitationCheckPage />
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
          <Link href="/questions" aria-current={path.startsWith('/questions') ? 'page' : undefined}>
            Questions
          </Link>
          <Link href="/library" aria-current={path.startsWith('/library') || path.startsWith('/citation') ? 'page' : undefined}>
            Library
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
